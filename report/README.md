# Report

LaTeX report, one file per section.

- `main.tex`: preamble and section order.
- `sections/`: one `.tex` file per section, numbered in report order.
- `figures/`: figures included in the report.
- `references.bib`: running bibliography in standard BibTeX format, printed in APA style with `apacite` and `bibtex`.

Build with:

```bash
latexmk -pdf main.tex
```

Citations use the `apacite` package with the standard `bibtex` program.
