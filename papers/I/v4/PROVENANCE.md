# Provenance and checks: Paper I, v4

## Text

AI-authored; none of it was written by a human. The submitter takes responsibility for the veracity of the text.

## How it was produced

This version revises v3 (13 December 2026; its submission to Hexagon as the next version of hexagon:2611.00851 was cancelled and never public). For the provenance of that text, see
`../v3/PROVENANCE.md`. The paper's own section "Authorship" (Section 1.5, p. 20) states who wrote and checked what, with each
model's setting.

Since v3:

- GPT-6 Astra (OpenAI), ChatGPT Pro mode, in the run S6_PROOF_AND_PROVENANCE_C2, revised the paper.
  - The run was sent on 13 December 2026 and continued from the first run's checkpoint 13.
  - This is the text of its checkpoint 8, saved at 00:35 UTC on 14 December 2026. The run's own note calls it "not the finished
    edition", and the run saved nothing after it.
  - Its records are on the branch `unreleased` of this repository, under `pro_returns/S6_PROOF_AND_PROVENANCE_C2/`.
- Claude Opus 5.5 (Anthropic), at effort max, read every change from v3 to this text on 14 December 2026, before 03:00 UTC (227
  changed blocks).
  - It removed the address of one copy of a book put online by others: Gel'fand, Graev and Vilenkin, volume 5, on archive.org. The
    citation stays.
  - It typeset the paper.
  - The links to the other papers of the series lead to their fixed addresses on openmaths.org.
- Where it was published: on openmaths.org, on 14 December 2026, at 15:34 UTC (time corrected on 15 December 2026).
- On Hexagon (corrected on 15 December 2026): its Sections 23–26 and the appendices were posted as a separate part, S6 I.2, on the
  record hexagon:2612.01905. The first submission (2612.01905v1, 14 December, 02:33 UTC) was paused by us before Hexagon's review;
  the second (2612.01905v2, committed 14 December at 05:25 UTC) became public on 15 December 2026 at 07:32:53 UTC. The first part,
  S6 I.1 (Sections 1–22), was never posted. The record hexagon:2612.01905 was withdrawn on 15 December at 13:29 UTC as a
  duplicate of hexagon:2611.00851, whose next public version contains all of it. The series is posted only as five whole papers:
  version 5 is under review as the next version of hexagon:2611.00851 (2611.00851v7).

What changed since v3:

- **New: Theorem B.1 (tag IA35).** For every elliptic curve E over ℚ̄ and every nontorsion point P of E(ℚ̄), the normalized norm
  N(P) = e^{−λ_∞(P)} is transcendental. Equivalently, the fibre of the diagonal extension G_P over P has no algebraic point of its
  maximal compact subgroup.
  - It rests on Theorem 7.3 of OpenAI's manuscript "Monodromy and algebraic relations among periods" (9 December 2026), used as a
    theorem, as the paper says.
  - It answers the question that v3 left open in Appendix B. That appendix is now titled "Transcendence of the normalized norm".
  - The relative-period statement is now the diagonal case of the relative semi-abelian conjecture of Bertolin, Philippon, B. Saha
    and E. Saha.
- **New: Corollary 25.19 (tag IA36).** #Ш(E_i/ℚ) = 1 for rows 2–7, 9 and 10 of the eleven rational CM fibres, and = 9 for row 11.
  - It rests on Theorem 1.1 of OpenAI's manuscript "Exact Birch–Swinnerton-Dyer formula from low Selmer corank" (7 October 2026),
    used as a theorem, as the paper says.
  - It settles the 3-primary part for row 11, which v3 left open.
- **A new source note on Buchdahl (1999), Theorem 11** (in Appendix C).
  - The proof asserts L¹ coefficients for a limit of positive currents, and the note gives a counterexample on ℙ¹ × ℙ¹.
  - The theorem and its use here stand, because the later steps need only a positive current of order zero.
- **Printed credit lines.** The printed "Uses" lines are removed from 46 statements.
  - Every removed source is still cited where it is used.
  - The one exception is Jetchev (2008), which is no longer used: its sentence is replaced by a check of the hypotheses of
    Kolyvagin's theorem in the form stated by Gross (1991). The bibliography keeps the entry.
- **Outlines.** Outlines of proofs and section introductions are added, and source paragraphs are moved into the proofs they serve.
- **Proofs written out:**
  - the degree-eight construction in B.4.11;
  - the comparison curve of row 11 over ℚ(√3): the discriminant identity, Tate's algorithm, a 5-division certificate and the
    2-isogeny descent curves;
  - the parameter domain;
  - the three integral images and the four fixed-set tables of §17;
  - the integral H² computation in the proof of Theorem A.4 (tag 02YR), now done by hand; the result ℤ ⊕ ℤ/2 is unchanged.
- **A sign convention made consistent.** The residual cusp defect (Definition 9.3, tag IP11) now uses the positive cusp-winding
  convention of §8, c(σ) = −[ℓ(σ)]. The statement of Theorem 9.4 (tag 032S) is unchanged.
- **Attributions sharpened.** Chen's Theorem 2.4(4) is named as the form of Steenbrink's theorem that is used, and Bierstone–Milman
  is cited for principalization.
- **The title** names the questions answered and the human inputs.
- **Programs.** A new program, `order_six_descent.py`, is added.

Two statements are new in this version (IA35, IA36) and none is dropped. `NUMBERS_FROM_v3.tsv` gives each tag's number in v3 and
in v4.

## How it was checked

- **Our reading.** Claude Opus 5.5 (Anthropic), at effort max, read every changed block and found no change that would mislead a
  reader. Among the steps it checked:
  - the proof of Theorem B.1, which is coherent given Theorem 7.3 of the cited manuscript;
  - the descent argument of Lemma 25.11;
  - the degree-eight construction, including the Künneth vanishing, generation in degree one and normality;
  - the counterexample of the Buchdahl note: φ + i∂∂̄g_n − p_n = −ε_n ω₂, with limit 3/2[D] + ½ω;
  - the three integral images 2ℤw + ℤd, ℤ(u+w) + 2ℤd and {rw + sd : r + s even};
  - the fixed-set tables for k = ±1 and ε = 0, 1;
  - the six triangulations of the prism.
- **The run C2's records.** They hold its check events. For Corollary 25.19 they cover the application only: corank one from rank
  one and Lemma 25.11, the real period, the height 2ĥ_O and the primitive index. The cited manuscripts' own proofs were not checked
  by the runs or by us.
- **Later reading.** Version 5 (`../v5/`) was read again in full by the run S6_PROOF_AND_PROVENANCE_C3.
- **The build.** It has no errors, no undefined references, no overfull boxes wider than 2 pt, no text outside a page and no
  unresolved reference. Pages 20 and 337 were rendered and looked at.

## Human understanding

No human has checked the mathematics.

## Files

| File | What it is |
|---|---|
| `S6_series_I.tex`, `xref_in.tex` | the source; `xref_in.tex` holds the labels of the other papers that this one cites, as web links |
| `S6_series_I.pdf` | the paper: 433 pages, 4,018 links |
| `STATEMENTS.tsv` | the 361 numbered statements with their permanent tags; `proof` gives the page, `depends_on` the tags its statement and proof cite |
| `NUMBERS_FROM_v3.tsv` | each tag's statement number in v3 and in v4 |
| `PROGRAMS.tsv` | the 85 programs the paper names (the same as in v5): path in this repository, SHA-256, size; 22 of them are in `../v5/programs/` |
| `PUBLISHED.md` | where this version was published |
| `MANIFEST.sha256` | checksums |

The text, programs and check records are dedicated to the public domain under CC0 1.0 Universal
(https://creativecommons.org/publicdomain/zero/1.0/).
