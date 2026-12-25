# Claims, Numbers and Notation

Read this before closing an abstract, highlights, conclusions, a graphical abstract or a cover letter.

## Claims

- **Give the gain with its cost.** If a method lowers one error and raises another, say both, also in the abstract, highlights and graphical abstract.
- **A high *p*-value is not equivalence.** Write "did not differ significantly", not "tie" or "equivalent". Equivalence needs its own test (`statistical-ml-audit`).
- **Check the interval of every metric** before a general "no significant difference". Limit the sentence to the metrics whose interval includes zero.
- **Match the test to the metric.** McNemar compares paired accuracy, not F1 or MCC; these need a paired permutation test or bootstrap.
- **In the abstract,** prefer the effect size with its interval to a list of *p*-values.
- **Keep disclosures.** If calibration used the labels, say so in the abstract; leaving it out looks like hidden circularity.
- **Citations.** Read the full text of a source that carries a claim. With the abstract only, cite the method and nothing more. Write "was associated with" when the source reports an association.
- **Terms.** Use the term that the manuscript defined, not synonyms.

## Numbers

1. Read each number from its table and write down the file, row and column.
2. Mark derived values, for example one minus a rate.
3. Use the same decimals everywhere, so that no second rounding appears.
4. Give the sample (*n*) and the denominator in the caption or sentence.
5. Count words and characters with a script on the final text.
6. List what was not checked.

Leave `[CONFIRM ...]` marks (phone, funding, contributions) open until the author gives the data.

## Notation

- In tables and figures, readers see `≥ ≤ μ × Δ` and a true minus sign, not `>=` or a hyphen. In the text, write ranges with "to" and limits in words, without en dashes (see `manuscript-qa`). The project's punctuation rule prevails.
- Code, file names, columns and CSV values stay ASCII.
- Subscripts and superscripts are applied when the Word file is built (`docx`).

## Order of work

Final figures, notation and text, Word file, automatic check (`manuscript-qa`), scientific review (`peer-review`). Close the abstract, highlights and cover letter after the notation step.
