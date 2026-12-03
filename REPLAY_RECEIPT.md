# Replay receipt

Package ds3-static-patch-repeated-levels 0.1.0-candidate (DOI 10.5281/zenodo.24767291).

## Release replay (publisher, 2026-12-03)

- Fresh copy of the approved candidate; cwd = code/; `uv run -q --no-project --python 3.12 --with mpmath==1.3.0
  python3 -I -B -O verify.py`. Interpreter printed inside the run: Python 3.12.11, macOS-27.2.1-arm64, mpmath 1.3.0
  (identical to results/interpreter.txt).
- verify.py: exit 0, empty stderr, about 21 seconds; output byte-identical to results/verify.txt, ending
  "All checks passed.".
- make_figure.py (numpy 2.3.5, scipy 1.16.3, matplotlib 3.10.8): exit 0; the regenerated contour-density.pdf is
  byte-identical to the shipped Figure 1.
- Negative controls under -O: verify.py with the interval-certificate threshold tightened from -0.441 to -0.5, and with
  the corrected Maloney-Witten target 24k-13 swapped for the printed 24k+11, each exit 1 with "CHECK FAILED".

## After the replay

Only the DOI on the title page (paper.tex line 7), the rebuilt PDF (pdflatex three times, -halt-on-error; 15 pages as
before; PDF text differs from the approved PDF only by the DOI line), the README (DOI, credit sentence, assurance and
comparison-policy text) and the release records were added. Code, results and Figure 1 are byte-identical to the
replayed candidate.

## Continuous integration

.github/workflows/replay.yml reruns verify.py under python -O on Linux (CPython 3.12, mpmath 1.3.0), compares the
output with results/verify.txt under the declared policy, and checks that both sabotaged copies exit 1 and that the
comparator rejects a changed certificate. Comparison policy (tools/compare_outputs.py): byte-identical passes; otherwise every line must be identical except the two floating-point diagnostic lines ("Totient sieve" and "Physical coupling"), whose numbers may differ by at most 1e-8 (or both be at most 1e-8 in size), with the sieve value inside -2.608..-2.607; verify.py itself tests these diagnostics against 1e-12 and 1e-8. Exact rational and interval certificate lines compare exactly. results/interpreter.txt is not compared.
