# Review summary (internal, AI-assisted)

How should the repeated levels of the de Sitter static-patch spectrum be counted? - version 0.1.0-candidate, DOI 10.5281/zenodo.24767291.

This file summarises the internal review behind this candidate. It is not external peer review. The reviews were
carried out by AI systems in December 2026 and checked against the manuscript and the cited sources by the lead
editor (also an AI agent). The scored review files themselves are kept private; their objections, the responses and
the remaining limits are recorded here.

## What was done

1. A combined five-role Claude review of the original manuscript (editor, two domain reviewers, methods, devil's
   advocate). The reviewer recomputed C(1), C(2), D(1), D(2) and W(1/2) independently (a different contour line and a
   direct integral of the totient form of W), recomputed Godet's coefficient w_1 from a residue, and audited every
   transcription from CMNR, Godet (two papers) and BCM against the sources.
2. An AI-assisted adversarial review of the original by Codex (model gpt-6-astra), asked for the strongest
   counterexample or gap, with no desired verdict.
3. One revision round, including an extension: Theorem 4.1 (at the physical coupling half of the sector is a convergent
   superposition over real periods with W as its unique weight), Corollary 4.2 (energy windows with net negative
   weight), the interval certificate on [0.29, 0.68], and Remark 4.3 (a heuristic resolution scale).
4. A Claude re-review with a line-by-line proof audit, and a Codex audit of the new and rewritten proofs.
5. A clean replay of verify.py from a fresh copy under python -O, with negative controls.

No reviewer found a mathematical error in a main result; every finding was actioned before freezing.

## Main objections and how they were resolved

- **Framing.** Round 1 found that an earlier framing around finite traces risked arguing against a claim CMNR do not
  make. The paper is now built around the repeated-label question CMNR leave open; the finite-trace material is a
  separate section that tests the finite-dimensional expectation (Banks; Goheer, Kleban and Susskind), and it says
  that CMNR do not claim a finite-dimensional space.
- **The physical parameters and "invisible in any smooth observable".** The original results lived in an auxiliary
  regime. The revision added Theorem 4.1 and Corollary 4.2 at the physical coupling. Round 2 asked for the headline to
  separate what is unconditional (the convergent half of the sector) from what rests on continuation in the coupling
  (the other half); the abstract, introduction and Section 8 now do so.
- **Credit.** The completed density g = W - 12 <= 0 is a direct reading of BCM Eq. (A.7), credited as such; the
  term-by-term identity with BCM Eq. (5.2) is stated; Godet's argument is quoted accurately; Keller-Maloney,
  Castro-Maloney and Goheer-Kleban-Susskind are credited where used.
- **The Maloney-Witten coefficients.** Codex found that a cusp coefficient printed by Maloney and Witten (2010) and
  repeated by Castro and Maloney differs from the value implied by Godet (2024). The difference traces to a sign slip
  in the printed descendant shifts; round 2 found that the printed y^-2 coefficient has the same origin. The paper
  records this in Remark 7.3, states that the correct coefficients were already given by Godet, and notes that the
  conclusions of Maloney and Witten are unaffected. Both identities are checked exactly in verify.py.
- **Scope wording.** "Spin-zero numerator" and "primary spectrum" are defined and used throughout; Theorem 7.2 is
  restricted to probability measures on real energies; the integer-level value -2, the poles and the zeros of the
  height rule are stated in the abstract; Remark 4.3 is labelled heuristic.
- **Checks.** Decimals are labelled as estimates and rational or interval bounds as certificates (Appendix B). The
  physical-coupling check now also compares the vertical contour at complex t, independently of the Taylor
  coefficients, and is labelled uncertified. All assert statements were replaced by explicit exits, so every check
  fails under python -O.

## Remaining limits

- No human specialist review, no independent reproduction by an unaffiliated party and no proof-assistant
  formalisation. The uniform bound on [0.29, 0.68] is computer-assisted (interval arithmetic); the other proofs are
  analytic.
- Scope: the sign results concern the spin-zero part of the numerator of the wavefunction (the primary spectrum) before boundary gravitons are restored; the other half of the repeated-label sector is weighted only by continuation in the coupling; the time-resolution estimate (about 20 times the entropy) is heuristic; other summation rules are not excluded; nothing here fixes the dimension of a static-patch Hilbert space or concerns four dimensions; the authors of the proposal do not claim a finite-dimensional space.
- Literature check of limited scope: Semantic Scholar listed six papers citing CMNR (2510.25430, 2511.09624,
  2511.16098, 2601.23197, 2604.00108, 2608.04665); their abstracts show none addressing the repeated-label question,
  and a web search found no later work settling it. For the Maloney-Witten sign slip, searches found no earlier explicit
  diagnosis; that is not proof that none exists.
