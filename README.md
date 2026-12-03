# How should the repeated levels of the de Sitter static-patch spectrum be counted?

Anonymous · Evidence Press · 2 December 2026 · text CC0-1.0, code MIT.

DOI: [10.5281/zenodo.24767291](https://doi.org/10.5281/zenodo.24767291) (this version; all versions: [10.5281/zenodo.24767290](https://doi.org/10.5281/zenodo.24767290)). Version 0.1.0-candidate. Release page: https://evidencepress.org/releases/ds3-static-patch-repeated-levels/

## What this is about

Chakravarty, Maloney, Namjou and Ross (JHEP 2025) proposed that the torus wavefunction of pure three-dimensional de Sitter gravity is a trace over the Hilbert space of a static patch. They read off a spectrum with integer degeneracies in which negative contributions are said to cancel in any smooth observable. In one part of that spectrum infinitely many label pairs (n, m) share each level x = n/m, and the authors left open how to sum them.

This paper answers that question for two natural rules:

- **Contour rule.** Evaluating the integral from which the spectrum was derived gives no discrete levels in this sector, only a continuous signed weight W(x) dx. W is negative on [0.29, 0.68] (certified, W < -0.44) and on intervals at arbitrarily large x. At the physical coupling, one half of the sector is a convergent superposition over positive real periods with W as its unique weight, so smooth energy windows see net negative weight.
- **Height rule.** Weighting labels by heights gives -2 at every integer level, a pole at every other level with squarefree denominator, and zero at the rest. After smearing it gives a distribution that is not a signed measure on any interval, and it has a natural boundary that blocks continuation to real periods.

Separately, reciprocal-time symmetry rules out an exact finite-dimensional trace for the nonconstant amplitude, with a mean-discrepancy formula for finite models, and two printed cusp coefficients of Maloney and Witten (2010), repeated in later work, are traced to a sign slip in their descendant shifts; the correct values were already given by Godet (2024).

Limits: the sign results concern the spin-zero part of the numerator (the primary spectrum), before boundary gravitons are restored; the second half of the sector is weighted by continuation in the coupling; nothing here fixes the dimension of a static-patch Hilbert space. This is an unrefereed candidate. Assurance: internal AI-assisted review (a combined five-role Claude review, a Claude re-review with proof audit, and a Codex (gpt-6-astra) adversarial review and proof audit, recorded as AI-assisted adversarial review), exact rational and interval certificates, floating-point diagnostics with stated tolerances, and a clean replay under python -O. It is not external peer review.

## Files

| File | Contents |
|---|---|
| paper.pdf | The paper |
| paper.tex, style.tex, oscillation.tex | LaTeX source (pdflatex twice) |
| contour-density.pdf | Figure 1 |
| code/verify.py | Checks: exact rational and interval certificates, plus floating-point diagnostics with stated tolerances |
| code/make_figure.py | Regenerates Figure 1 (not a certificate) |
| code/requirements.txt | Pinned versions |
| results/verify.txt, results/interpreter.txt | Recorded output and interpreter |
| refs.bib | Bibliography of the paper |
| AI_INDEX.md | Map of claims, locations and evidence |
| REVIEW_SUMMARY.md | Summary of the internal AI-assisted review (objections and responses) |
| RESEARCH_GATES.json | Contribution map, sources read and limitation records |
| REPLAY_RECEIPT.md, ENVIRONMENT.txt | Release replay and environment |
| tools/compare_outputs.py, .github/workflows/replay.yml | Output comparison policy and continuous integration |
| CITATION.cff, .zenodo.json, LICENSE.md, MANIFEST.sha256 | Citation, deposit metadata, licences and hashes |

## Reproducing

From `code/`: `uv run --python 3.12 --with mpmath==1.3.0 python3 -I -O verify.py` (about 20 seconds; prints "All checks passed." and exits 0; a failed check exits 1). Output should match `results/verify.txt`. Figure: `uv run --python 3.12 --with numpy==2.3.5 --with scipy==1.16.3 --with matplotlib==3.10.8 python3 -I make_figure.py`.

Continuous integration (GitHub Actions, Linux, CPython 3.12, mpmath 1.3.0) reruns `verify.py` under `python -O` in a fresh copy and compares the output with `results/verify.txt` using `tools/compare_outputs.py`: every other line, including all exact rational and interval certificates, must match byte for byte; only the two floating-point diagnostic lines ("Totient sieve" and "Physical coupling") may differ, numbers by at most 1e-8 (or both at most 1e-8 in size), with the sieve value inside -2.608..-2.607. `results/interpreter.txt` is not compared. The workflow also checks that a tightened interval threshold and a swapped Maloney-Witten target each make `verify.py` exit 1, and that the comparator rejects a changed certificate.
