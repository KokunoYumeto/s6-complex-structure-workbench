# Provenance and checks: Paper I, v5

## Text

AI-authored; none of it was written by a human. The submitter takes responsibility for the veracity of the text.

## How it was produced

This version revises v4, the text of checkpoint 8 of the run S6_PROOF_AND_PROVENANCE_C2 (14 December 2026). For the provenance of
v4 and of the versions before it, see `../v4/PROVENANCE.md`. The paper's own section "Authorship" (Section 1.5, p. 20) states who
wrote and checked what, with each model's setting.

Since v4:

- GPT-6 Astra (OpenAI), ChatGPT Pro mode, in the run S6_PROOF_AND_PROVENANCE_C3, revised and released the paper.
  - The run started at about 14:45 UTC on 14 December 2026 and continued from C2's checkpoint 8.
  - It read the whole paper in complementary scopes and revised it.
  - It accepted this text at 16:52 UTC and delivered it in its checkpoint 03, at 16:57 UTC. The released TeX has SHA-256
    25e60ee7….
  - Its account of the reading is `PROOFREAD.md`. Its check events for the statements of this paper are in `CHECK_EVENTS.tsv`.
- Claude Opus 5.5 (Anthropic), at effort max, read every change from v4 to v5 on 14 December 2026 (165 changed blocks of text).
  - It removed the address of one copy of a book put online by others: Gel'fand, Graev and Vilenkin, volume 5, on archive.org. The
    citation stays.
  - It typeset the paper.
  - The links to the other papers of the series lead to their fixed addresses on openmaths.org.
- On 15 December 2026 Claude Opus 5.5 (Anthropic), at effort max, changed the title page and the abstract, and nothing else, as
  `RELEASED.md` says: the title page carries only the title, and the abstract keeps its result sentences without those that
  only say whose theorems are used. The two byline lines of GPT-6.3 Astra became one. The paper was typeset again. Later the same day it cut the PDF's
  metadata title in the same way (one line of the source); every page is as before.

What changed since v4:

- The authorship section names every model with its setting and says once that no human review is recorded. The source notes no
  longer repeat it.
- Outlines of proofs and other wording are rewritten. Symbols that clashed are renamed:
  - κ_j becomes ε_j^lift;
  - the line 𝓛 of §7.3 becomes 𝓛_hom;
  - A_j becomes 𝒜_j;
  - the sheaves E and 𝒜 of §8.3 become 𝓔 and 𝒯;
  - c_n in the recurrence of §19 becomes e_n.
- Proposition 2.12 (tag 01QA): the comparison of the transported period lift with Engel's reference is written out, with its orders
  at the two finite centres and at the cusp.
- Proposition 11.2 (tag 01QS): the proof now gives the values x(6P) = 64/81 at t = 0 and x(6P) = 1/16 at t = 1.
- Proposition 5.2 (tag 001L): the derivation of ∂_τ℘ from the theta heat identity is written out.
  - Proposition 20.14 (tag 032M) is now proved from it.
- §25.1: the equality Sel₂(E_i/ℚ) = δ(E_i(ℚ)/2E_i(ℚ)) for rows 6–11 is now proved inside the lemma on the finite cubic ranks.
  - The vanishing of Ш(E_i/ℚ)[2] there follows from it.
- The Riemann polarization criterion is cited to Schnell (2019), Theorem 4.4, p. 3.
- The program table points to the program index, which is `PROGRAMS.tsv` here.
- Bibliography: places, pages and DOIs are completed. A copy of an Acta Arithmetica article is replaced by its DOI.

No statement is new in this version and none is dropped. `NUMBERS_FROM_v4.tsv` gives each tag's number in v4 and in v5.

## How it was checked

- **The run C3's reading.** `PROOFREAD.md` gives the verdict "matches".
  - Every statement, proof and paragraph was read in complementary scopes by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
  - An independent reviewer read the main statements A–G and challenged the uses of the Selmer and period inputs.
  - The record says that this is a joint reading, not one reader's reading of every proof.
- **Our reading.** Claude Opus 5.5 (Anthropic), at effort max, read every change since v4 and found no error that would mislead a
  reader. It recomputed:
  - x(6P) from P = (0, t²(t−1)/2) on Y² = X³ − (3/4)t³(t−1)X + (1/4)t⁴(t−1)², by the chord-and-tangent law in SymPy. This gives
    the printed rational function and the two values.
  - ∂_τ℘ from the heat identity.
  - The factorization ∂_τD_part = iZ(3ZP − 2g₂)/(4π²P), as 6/π times the identity of Proposition 5.2.
  - The fixed-point criterion for affine involutions in §17.
- **Two inputs that are manuscripts.** Two statements rest on manuscripts of OpenAI that are used as theorems, as the paper says. The
  runs checked how they are applied, not the manuscripts' own proofs.
  - Theorem B.1 (tag IA35) rests on Theorem 7.3 of "Monodromy and algebraic relations among periods" (9 December 2026).
  - Corollary 25.19 (tag IA36) rests on Theorem 1.1 of "Exact Birch–Swinnerton-Dyer formula from low Selmer corank" (7 October
    2026).
- **Source notes.** Each source note states, in its own text, how far it was checked.
- **Programs.** The paper names 85 programs. Each one's path and SHA-256 are in `PROGRAMS.tsv`, and each was compared with the run's
  index.
  - 63 are in this repository under `pro_returns/`.
  - The other 22 are in `programs/` here.
  - The run records that it located and hashed them. It does not claim to have run them again.
- **The build.** It has no errors, no undefined references, no overfull boxes wider than 2 pt, no text outside a page and no
  unresolved reference. Pages 1, 18, 81, 179, 383 and 434 were rendered and looked at. After the change of 15 December the
  build was checked again in the same way (435 pages, every label's number and page as before), and pages 1 and 2 were rendered
  and looked at.

## Human understanding

No human has checked the mathematics.

## Files

| File | What it is |
|---|---|
| `S6_series_I.tex`, `xref_in.tex` | the source; `xref_in.tex` holds the labels of the other papers that this one cites, as web links |
| `S6_series_I.pdf` | the paper: 435 pages, 3,966 links |
| `STATEMENTS.tsv` | the 361 numbered statements with their permanent tags; `proof` gives the page, `depends_on` the tags its statement and proof cite |
| `NUMBERS_FROM_v4.tsv` | each tag's statement number in v4 and in v5 |
| `PROGRAMS.tsv` | the 85 programs the paper names: path in this repository, SHA-256, size, and the run's note on each |
| `programs/` | the 22 programs that were not yet in this repository |
| `CHECK_EVENTS.tsv` | the check events for this paper's statements in the run C3's record (checkpoint 08); the `evidence` paths are in the run's checkpoint |
| `PROOFREAD.md` | the run C3's account of its reading of the whole paper |
| `RELEASED.md` | where this version was released and published |
| `MANIFEST.sha256` | checksums |

The text, programs and check records are dedicated to the public domain under CC0 1.0 Universal
(https://creativecommons.org/publicdomain/zero/1.0/).
