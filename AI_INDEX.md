# AI index: How should the repeated levels of the de Sitter static-patch spectrum be counted? (v0.1.0-candidate)

Machine-oriented map of claims, evidence and limits. Human readers should start with [README.md](README.md) and the
paper [paper.pdf](paper.pdf) (source [paper.tex](paper.tex), [style.tex](style.tex), [oscillation.tex](oscillation.tex);
Section 1 states the problem, what was known and what is new; Section 2 fixes notation and the two summation rules;
Section 3 the contour rule; Section 4 the physical coupling; Section 5 the height rule; Section 6 continuation;
Section 7 finite traces and the Maloney-Witten remark; Section 8 scope, limits and the AI-use statement; Appendix A
tail oscillations; Appendix B the checks).
DOI 10.5281/zenodo.24767291 (concept 10.5281/zenodo.24767290).
Status: unrefereed candidate; internal AI-assisted review (Claude review, re-review and proof audit; Codex gpt-6-astra
adversarial review and proof audit), exact and interval certificates, floating-point diagnostics and a clean replay only.

## Notation

tau = u + iy, y = T/(2 pi), q = e^(2 pi i tau). Coupling alpha = l/(4G) > 0; Q^2 = -2 - i alpha, Qtilde^2 = 2 - i alpha,
b^2 = i lambda. Repeated-label term sum_(m,n>=1) mu(m) exp[-pi t (n/m)^2], t = y/Q^2, level x = n/m. Contour rule:
C(t) = (1/2 pi i) int F(s) fhat_t(s) ds, F(s) = zeta(s)/zeta(-s). Contour density
W(x) = 12 - (2/x) sum_n (phi(n)/n)[1 - cos(2 pi x/n)]. Height rule: factor m^(-s) (or H(m,n)^(-s)) continued to s = 0;
D(t) its heat transform; A(k) = prod_(p|k) (1 - p) (OEIS A023900). Class M: signed measures finite on compacts with
int exp(-delta x^2) d|nu| finite for all delta > 0. K(y) normalised spectral form factor; p_E level probabilities.

## Claims and where they are proved

| ID | Claim | Location | Status / evidence |
|---|---|---|---|
| CONTOUR | The contour of CMNR Eq. (4.5) pairs with tests as W(x) dx; W bounded, W(0) = 12, W(1/2) < -0.5302, W < -0.44 on [0.29, 0.68] | Theorem 3.1 | written proof (Mellin transform, functional equation); uniform interval bound computer-assisted: `results/verify.txt` "Interval certificate" (W < -0.44103, 390 subintervals, N = 400), "Five-term witness" |
| PROBES | C(1) ~ 1.0432009467, C(2) ~ 1.1456872698 (estimates); certified 0.10224 < C(2) - C(1) < 0.10273, so W dx is not a positive measure | Section 3, Eq. (7) | rational enclosures: "Certified increase"; vertical contour at two meshes vs power series (diagnostic) |
| TOTAL | C(t) -> 1 as t -> 0: CMNR's formal total of one is the Abel-smoothed total of W | Section 3 | written proof |
| PHYSICAL | At physical coupling the Qtilde reflected term is an absolutely convergent superposition over real periods with W the unique weight in class M | Theorem 4.1 | written proof (Laplace uniqueness, Stone-Weierstrass); "Physical coupling alpha=2" diagnostic (3.4e-30 vs 1e-12; 5.6e-13 vs 1e-8; not certified) |
| WINDOWS | Smooth nonnegative real-energy windows with net negative weight from the Qtilde half plus chi[b] atoms; explicit window (0.36, 0.48) for alpha >= 10; windows at arbitrarily high energy; the Q half adds the same sign only under a continuation prescription | Corollary 4.2 | written proof; "alpha=10/100/1000" atom checks |
| RESOLUTION | Window width ~ 0.05/alpha; 2 pi/width ~ 20 S_GH | Remark 4.3 | heuristic, not a theorem |
| FIBRE | Height m^(-s): level a/b gets d_b(s); d_b(0) = -2 for b = 1, pole of order omega(b) for squarefree b > 1, zero otherwise | Eq. (8) | written proof; "Reduced denominator" lines (s = 4) |
| NONMEASURE | The continued grid T_0 (Fourier coefficients A(k)) is not a signed or complex measure on any open interval; same for smooth homogeneous heights and bounded cutoffs | Theorem 5.1 | written proof (Chinese remainder theorem, Dirichlet); "Fourier coefficients" and grid-sum lines |
| BOUNDARY | The height-rule transform has the imaginary t-axis as a natural boundary; the contour transform continues across it; at physical coupling nothing else in the spin-zero numerator cancels it | Theorem 6.1 | written proof (Polya-Carlson, Fabry); "Dirichlet s=4" Poisson check; D(1), D(2) values |
| RECIPROCAL | A continuous PSL(2,Z)-invariant function entire in y on rational vertical lines is constant; no exact finite-dimensional trace of the nonconstant amplitude | Theorem 7.1 | written proof |
| DEFECT | Long-time mean of abs(K(y) - K(1/y)) equals 1 - sum p_E^2 (1 - 1/D for D nondegenerate levels), with a finite-L error bound | Theorem 7.2 | written proof (Wiener); "Two-level mean discrepancy" (0.50182 at L = 100, bound 0.0100) |
| CUSP | w_0 = -6, w_1 nonzero from Godet Eq. (3.70); a finite exponential sum cannot match w_1/y | Section 7.3, Eq. (16) | written argument; source transcription audited |
| MW | Maloney-Witten Eq. (3.13) printed 24k+11 and the printed y^-2 coefficient follow from a sign slip in their Eq. (3.7) descendant shifts; corrected values 24k-13 and Godet's w_2 (already in Godet 2024); MW conclusions unaffected | Remark 7.3 | exact polynomial identities: "Cusp coefficients" line |
| TAIL | W(x) -> 0 with lim sup xW = +infinity and lim inf xW = -infinity | Proposition A.1 | written proof |

## Evidence

- [code/verify.py](code/verify.py) -> [results/verify.txt](results/verify.txt): exact rational and interval
  certificates and floating-point diagnostics, listed in Appendix B; exits 1 on any failed check (no assert).
- [code/make_figure.py](code/make_figure.py) -> Figure 1 ([contour-density.pdf](contour-density.pdf)); not a
  certificate.
- [results/interpreter.txt](results/interpreter.txt), [code/requirements.txt](code/requirements.txt): interpreter
  and pins. [tools/compare_outputs.py](tools/compare_outputs.py): comparison policy;
  [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md), [ENVIRONMENT.txt](ENVIRONMENT.txt): release replay;
  [REVIEW_SUMMARY.md](REVIEW_SUMMARY.md): internal review; [RESEARCH_GATES.json](RESEARCH_GATES.json): contribution
  map, sources and limitation records; [refs.bib](refs.bib): bibliography.

## Credit and limits

- Credit: Chakravarty, Maloney, Namjou and Ross (the proposal, the spectrum, the open question and footnote 12);
  Godet (Mobius q-expansion, cusp coefficients, A(k)/k in a norm calculation); Benjamin, Collier and Maloney (totient
  kernel, heat series Eq. 5.2, threshold term, g <= 0 from Eq. A.7); Keller and Maloney; Maloney and Witten and Castro
  and Maloney (inverse-power trace test); Goheer, Kleban and Susskind (older finite-dS obstruction); Wiener (mean-square
  identity); Polya, Carlson and Fabry (natural boundaries).
- Scope: the sign results concern the spin-zero part of the numerator of the wavefunction (the primary spectrum) before boundary gravitons are restored; the other half of the repeated-label sector is weighted only by continuation in the coupling; the time-resolution estimate (about 20 times the entropy) is heuristic; other summation rules are not excluded; nothing here fixes the dimension of a static-patch Hilbert space or concerns four dimensions; the authors of the proposal do not claim a finite-dimensional space.
- No human referee, independent reproduction or proof-assistant formalisation. Literature check of limited scope.

## Replay and records

Commands in [README.md](README.md). CI: [.github/workflows/replay.yml](.github/workflows/replay.yml). Hashes:
[MANIFEST.sha256](MANIFEST.sha256). Licences: [LICENSE.md](LICENSE.md); citation: [CITATION.cff](CITATION.cff);
deposit metadata: [.zenodo.json](.zenodo.json).
