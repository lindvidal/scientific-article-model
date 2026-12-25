---
name: scientific-literature-research
description: "Finds peer-reviewed papers, verifies DOIs with Crossref and compiles APA 7th references with a Q1-first quality filter. Use for literature reviews, citation discovery, DOI verification or reference lists in any project."
---

# Scientific Literature Research (`scientific-literature-research`)

## When to Use

- Run a literature review or find papers that support a claim.
- Verify DOIs or format a reference list.

## Requirements

- Internet access. `verify_doi.py` uses only the Python standard library and sends no personal data to Crossref.
- Run scripts from the repository root with the project's Python (`.venv` when it exists). `<skill-dir>` is the folder that holds this `SKILL.md`.

Follow project rules when present (for example `.agents/rules/literature.md`).

## Workflow

1. **Scope:** state the question, period, domain and inclusion criteria before searching. If the agent can delegate a broad sweep, use its strongest model for synthesis and verify the result yourself.
2. **Anti-Hallucination & Live Verification (CRITICAL):** NEVER generate citations, DOIs, journal names, or Impact Factors from memory. Verify every reference in the current session using [verify_doi.py](./scripts/verify_doi.py) (Crossref to APA 7th), web search or OpenAlex:
   ```text
   python <skill-dir>/scripts/verify_doi.py 10.1029/2007JD009214
   python <skill-dir>/scripts/verify_doi.py --file dois.txt --json
   python <skill-dir>/scripts/verify_doi.py --query "title or authors"
   ```
   A DOI that resolves proves that the paper exists, not that it supports the sentence: check the abstract or full text too.
   A DOI missing from Crossref can belong to another agency: `https://doi.org/ra/<prefix>` names it. Japanese journals (J-STAGE, for example prefix `10.57466`) use JaLC: `https://api.japanlinkcenter.org/dois/<doi>`.
3. **Quality Filter (Q1 First; Peer-Reviewed Journal Articles Only):**
   - Strictly prioritize **Q1 peer-reviewed journal articles** (e.g., *Journal of Hydrology*, *Water Resources Research*, *International Journal of Climatology*, *Atmospheric Research*, *Journal of Hydrometeorology*, *Nature* / *Scientific Data*).
   - Cite **Q2** journals only when no suitable Q1 paper exists; exclude technical reports (e.g., OSTI/DTIC), workshop summaries, theses, and non-peer-reviewed grey literature unless mandatory official standards/agencies (e.g., WMO, IBGE) or explicit user instructions require them.
4. **APA / Elsevier Citation Formatting:**
   - **Reference list entries:** Format in strict **APA 7th style**, including full authors, year, title, italicized journal name, volume(issue), pages/article number, and clickable DOI URL (`https://doi.org/...`).
   - **JCR Impact Factor:** Append `[Impact Factor: X.Y]` **only** when directly retrieved and verified from an authoritative source during the session—omit rather than guess.
   - **In-text sorting & conjunctions:** Sort same-author multi-year citations chronologically ascending with commas (`(Dubreuil et al., 2017, 2018)`), sort multi-author parenthetical groups alphabetically (`(Freitas et al., 2020; Gadelha et al., 2019)`, single-author entries before `et al.`), use `and` for Elsevier journals (*Journal of Hydrology*, *Atmospheric Research*) or when workspace rules specify it (and `&` inside parenthetical citations only when strict APA 7th without Elsevier override is requested), and preserve diacritics (`Demšar`, `García`).
5. **Output & Scope:** Save curated lists to the repository's designated references file (or `docs/references/`) and enforce domain/method constraints (e.g., applied environmental/hydrometeorological ML, shallow learning only when specified).

## Related Skills

- `q1-article`: in-text citations and reference parity.
- `peer-review`: claim-to-evidence audit.
