"""Read-only checks of a journal submission folder. Usage:
python check_package.py FOLDER [--journal NAME] [--old-journal NAME] [--abstract-max N]
Exit code 1 when there is at least one FAIL. A clean result does not replace the manual checks."""
import argparse, difflib, re, sys
from pathlib import Path

import docx
from docx.enum.text import WD_COLOR_INDEX  # noqa: F401  (fails early on a wrong 'docx' package)
from docx.oxml.ns import qn
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
sys.stdout.reconfigure(encoding="utf-8")
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
count = {"FAIL": 0, "WARN": 0}
seen = set()


def say(level, where, text):
    if (level, where, text) in seen:
        return
    seen.add((level, where, text))
    count[level] = count.get(level, 0) + 1
    print(f"[{level}] {where}: {text}")


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def paras(d):
    """All body paragraphs, tables included, without deleted text."""
    out = []
    for p in d.element.body.iter(W + "p"):
        t = norm("".join(x.text or "" for x in p.iter(W + "t")))
        if t:
            out.append(t)
    return out


def kind(p):
    n = re.sub(r"[^a-z0-9]+", " ", p.stem.lower())
    img = p.suffix.lower() in IMG
    if "graphical" in n:
        return "graphical"
    if img:
        return "figure" if re.search(r"\bfig", n) else "image"
    if p.suffix.lower() != ".docx":
        return "other"
    for key, words in (("response", ("reviewer", "response", "rebuttal")), ("cover", ("cover",)),
                       ("highlights", ("highlights",)), ("credit", ("credit",)),
                       ("declaration", ("declaration", "competing")), ("supplementary", ("supplement",)),
                       ("manuscript", ("manuscript",)), ("abstract", ("abstract",))):
        if any(w in n for w in words):
            return key
    return "table" if re.search(r"\btable ?\d", n) else "other"


IMG = {".tif", ".tiff", ".png", ".jpg", ".jpeg"}
ap = argparse.ArgumentParser()
ap.add_argument("folder", type=Path)
ap.add_argument("--journal")
ap.add_argument("--old-journal")
ap.add_argument("--abstract-max", type=int)
a = ap.parse_args()
if not a.folder.is_dir():
    sys.exit(f"Not a folder: {a.folder}")

files = {}
for p in sorted(a.folder.rglob("*")):
    if p.is_file() and not p.name.startswith("~$"):
        files.setdefault(kind(p), []).append(p)
if files.get("other"):
    say("INFO", "folder", "not checked: " + ", ".join(p.name for p in files["other"]))
for k in ("manuscript", "cover", "highlights", "declaration", "credit", "figure", "graphical"):
    if k not in files:
        say("WARN", "folder", f"no {k} file found (check if the journal asks for it)")

docs = {}
for ps in files.values():
    for p in ps:
        if p.suffix.lower() == ".docx":
            try:
                docs[p] = docx.Document(str(p))
            except Exception as e:
                say("FAIL", p.name, f"cannot open: {e}")
text = {p: paras(d) for p, d in docs.items()}

LEFT = re.compile(r"\b[Xx]{2,}\b|\bL[Xx]{2,}\b|\bTODO\b|\bTBD\b|TO CONFIRM|lorem ipsum|Error! Reference|Erro! ")
for p, d in docs.items():
    joined = "\n".join(text[p])
    hits = sorted({m.group(0) for m in LEFT.finditer(joined)})
    if hits:
        say("FAIL", p.name, f"leftover placeholders: {hits}")
    before_refs = re.split(r"(?im)^\W*references\W*$", joined)[0]
    if a.old_journal and a.old_journal.lower() in before_refs.lower():
        say("FAIL", p.name, f"mentions the previous journal '{a.old_journal}' outside the references")
    root = d.element
    if any(True for _ in root.iter(W + "ins", W + "del")):
        say("WARN", p.name, "has tracked changes")
    if any(True for _ in root.iter(W + "commentReference")):
        say("WARN", p.name, "has comments")

for p in files.get("cover", []):
    if p in text and a.journal and a.journal.lower() not in " ".join(text[p]).lower():
        say("FAIL", p.name, f"does not name the journal '{a.journal}'")

for p in files.get("highlights", []):
    b = [t for t in text.get(p, []) if not re.fullmatch(r"highlights:?", t, re.I)]
    if not 3 <= len(b) <= 5:
        say("FAIL", p.name, f"{len(b)} bullets (3 to 5 expected)")
    for t in b:
        if len(t) > 85:
            say("FAIL", p.name, f"{len(t)} characters (max 85): {t}")


def abstract(lines):
    for i, t in enumerate(lines):
        m = re.match(r"abstract\b[:.]?\s*(.*)", t, re.I)
        if m:
            body = [m.group(1)]
            for u in lines[i + 1:]:
                if re.match(r"(key ?words|1\.? +introduction|introduction$)", u, re.I):
                    break
                body.append(u)
            return norm(" ".join(body))
    return None


ms = [p for p in files.get("manuscript", []) if p in docs]
own = [abstract(text[p]) for p in files.get("abstract", []) if p in text]
for p in ms:
    d, tx = docs[p], text[p]
    ab = abstract(tx)
    if ab:
        n = len(ab.split())
        over = a.abstract_max and n > a.abstract_max
        say("FAIL" if over else "INFO", p.name, f"abstract has {n} words" + (f" (max {a.abstract_max})" if a.abstract_max else ""))
        if own and own[0] and own[0] != ab:
            x, y = ab.split(), own[0].split()
            diff = [f"'{' '.join(x[i:j])}' vs '{' '.join(y[k:l])}'" for op, i, j, k, l in
                    difflib.SequenceMatcher(None, x, y, False).get_opcodes() if op != "equal"]
            say("FAIL", p.name, "abstract differs from the separate file (manuscript vs file): " + "; ".join(diff[:5]))
    else:
        say("WARN", p.name, "abstract not found")
    for i, s in enumerate(d.sections, 1):
        ln = s._sectPr.find(qn("w:lnNumType"))
        if ln is None or ln.get(qn("w:restart")) != "continuous":
            say("FAIL", p.name, f"section {i} has no continuous line numbering")
    foot = "".join(x._element.xml for s in d.sections for x in
                   (s.footer, s.header, s.first_page_footer, s.even_page_footer))
    if not re.search(r"(instrText[^>]*>|w:instr=\")\s*PAGE\b", foot):
        say("FAIL", p.name, "no page number field in header or footer")
    if any(True for _ in d.element.body.iter(W + "drawing", W + "pict")):
        say("WARN", p.name, "has images or shapes inside")
    for label, pat, kd in (("Fig", r"Fig(?:ure|\.)?", "figure"), ("Table", r"Table", "table")):
        marks = [int(m.group(1)) for t in tx if (m := re.match(rf"INSERT {pat}\s*(\d+)", t, re.I))]
        # A caption is the paragraph right after its marker; else a paragraph that starts with a bold label.
        caps = [int(m.group(1)) for i, t in enumerate(tx[1:], 1)
                if (m := re.match(rf"{pat}\s*(\d+)", t)) and re.match(rf"INSERT {pat}", tx[i - 1], re.I)]
        rest = " ".join(t for i, t in enumerate(tx) if not re.match(r"INSERT ", t, re.I)
                        and not (i and re.match(r"INSERT ", tx[i - 1], re.I)))
        cited = [int(n) for n in re.findall(rf"\b{pat}\s*(\d+)", rest)]
        have = set()
        for f in files.get(kd, []):
            m = re.search(r"(?:fig(?:ura|ure)?|table)[^a-z0-9]*(\d+)", f.stem, re.I)
            if m:
                have.add(int(m.group(1)))
        if not marks:
            say("INFO", p.name, f"no INSERT {label} markers; {label} checks limited to citations")
        elif marks != list(range(1, len(marks) + 1)):
            say("FAIL", p.name, f"{label} markers out of order: {marks}")
        if marks and caps != marks:
            say("FAIL", p.name, f"{label} captions {caps} do not follow markers {marks}")
        for n in sorted(set(marks) - set(cited)):
            say("FAIL", p.name, f"{label} {n} never cited in the text")
        for n in sorted(set(cited) - set(marks)) if marks else []:
            say("WARN", p.name, f"{label} {n} cited but has no marker (maybe another paper's {label})")
        for n in sorted((set(marks) or set(cited)) - have):
            say("FAIL", "folder", f"no file for {label} {n}")

hi = [p for p in ms if re.search(r"highlighted|marked", p.stem, re.I)]
cl = [p for p in ms if re.search(r"clean", p.stem, re.I) or (hi and p not in hi)]
if hi and cl:
    same = text[hi[0]] == text[cl[0]]
    say("INFO" if same else "FAIL", "highlighted vs clean", "identical text" if same else "text differs")
    if any(True for _ in docs[cl[0]].element.body.iter(W + "highlight")):
        say("WARN", cl[0].name, "clean version still has highlighted text")

for p in files.get("declaration", []):
    t = " ".join(text.get(p, []))
    ticked, empty = len(re.findall("[☒☑]", t)), t.count("☐")
    if ticked + empty and ticked != 1:
        say("FAIL", p.name, f"{ticked} options ticked (1 expected)")

for p in files.get("response", []):
    for t in text.get(p, []):
        if re.match(r"L\s*[\d-]*\s*:", t) and not re.match(r"L\s*\d", t):
            say("FAIL", p.name, f"line reference without number: {t[:50]}")
    if ms:
        n = sum(bool(re.match(r"L\s*\d+", t)) for t in text.get(p, []))
        say("INFO", p.name, f"{n} line references: check them in Word against the final file")

for p in files.get("figure", []) + files.get("graphical", []):
    if p.suffix.lower() not in IMG:
        continue
    try:
        im = Image.open(p)
    except Exception as e:
        say("FAIL", p.name, f"cannot open: {e}")
        continue
    w, h = im.size
    if p in files.get("graphical", []):
        if w < 1328 or h < 531:
            say("FAIL", p.name, f"{w}x{h} px (minimum 1328x531)")
        continue
    dpi = float(im.info.get("dpi", (0, 0))[0] or 0)
    if dpi < 72:
        say("FAIL", p.name, f"dpi tag missing or wrong ({dpi:g}); at 190 mm it has {w / (190 / 25.4):.0f} dpi")
    else:
        mm = w / dpi * 25.4
        if round(dpi) < 300:
            say("FAIL", p.name, f"{dpi:.0f} dpi (minimum 300)")
        if mm > 191:
            say("WARN", p.name, f"{mm:.0f} mm wide (max 190); reduced to 190 mm it has {w / (190 / 25.4):.0f} dpi")
    if im.mode in ("RGBA", "LA", "CMYK") or "transparency" in im.info:
        say("WARN", p.name, f"mode {im.mode}: save as RGB")

print(f"\n{count['FAIL']} FAIL, {count['WARN']} WARN")
sys.exit(1 if count["FAIL"] else 0)
