# Bulk Edits in Manuscript Files

Read this before changing the same symbol, term or number in many places.

1. **Read whole lines.** Search tools can cut long paragraphs and hide matches.
2. **List first.** Show file, line and excerpt, and count occurrences, not lines. Stop if the count differs from the agreed one.
3. **Keep the line endings.** Each file can use a different one. Read and write bytes, and count `\r\n` and `\n` in Python.
4. **Minus sign:** `(?<![\w.])-(?=\d)` finds the hyphen used as a sign. It leaves names such as `3-NN` and exponents such as `h^-1` alone.
5. **Leave alone** code, file names, columns, data keys and DOIs.
6. **Undo test.** Reverse the substitutions in memory; the result must equal the original byte for byte.
7. **Generated tables** are changed in their generator and pasted again, never edited by hand.
