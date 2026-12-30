# The Laniakean Hypothesis

This archive contains the editable LaTeX sources for the Technical Paper and the Initiation Paper, the figures and the calculations used for the worked examples. The two finished reports are provided separately.

## Check the calculations

Run the following commands from this directory with Python 3.9 or later. No extra Python packages are needed for the numerical checks.

```sh
python3 verify.py
python3 extra.py
```

The first program prints the values in `results.txt` and stops if a check fails. The finite checks cover repeated prime powers through 100, binary sequences up to length 10, the point counts and modular coefficients at odd primes through 97, the zeta sum and product at three cutoffs, the period ratios, visibility and the signal horizon. The calculations verify examples only. They do not test the proposed ontology, recheck the Lean submissions or establish the existence of a prime-generating physical system.

The second program checks the divisor identity through 100, evaluations in finite residue rings, the local power traces for the curve, the triangular test function in Appendix A.1, the simultaneous scale test, purity and the memory example. Its output is in `extra-results.txt`. Both sets of code use only the Python standard library.

## Build the reports

Use a standard TeX Live installation with pdfLaTeX, Latin Modern, AMS packages, geometry, microtype, booktabs, enumitem, graphicx, hyperref and bookmark. Keep the figures directory next to the TeX files. The included vector figures allow the reports to be built without Python. Repeat each command to resolve citations and equation references.

```sh
pdflatex -halt-on-error technical.tex
pdflatex -halt-on-error technical.tex
pdflatex -halt-on-error technical.tex
pdflatex -halt-on-error initiation.tex
pdflatex -halt-on-error initiation.tex
```

The output files are `technical.pdf` and `initiation.pdf`. Edit shared typesetting in `preamble.tex`. The bibliography is embedded in the technical source.

To regenerate the three vector diagrams, use Python with ReportLab installed and run `python3 figures.py`. The scaling to ten seconds and the choice of 100 Hz are illustrative assumptions. No observed data were imported.

