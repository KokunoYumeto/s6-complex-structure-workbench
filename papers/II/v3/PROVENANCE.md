# Provenance and checks: Paper II, v3

## Text

AI-authored; none of it was written by a human. The submitter takes responsibility for the veracity of the text.

## How it was produced

This version revises v2, the text of checkpoint 8 of the run S6_PROOF_AND_PROVENANCE_C2 (14 December 2026). For the provenance of
v2 and of v1, see `../v2/PROVENANCE.md`. The paper's own section "Authorship" (Section 1.6, p. 24) states who wrote and checked
what, with each model's setting.

Since v2:

- GPT-6 Astra (OpenAI), ChatGPT Pro mode, in the run S6_PROOF_AND_PROVENANCE_C3, revised and released the paper.
  - The run started at about 14:45 UTC on 14 December 2026 and continued from C2's checkpoint 8.
  - Its coordinator and its geometry, limits and construction readers read the whole paper in complementary regions, and it
    revised the paper.
  - It accepted this text at 19:50 UTC and delivered it in its checkpoint 07, at 19:57 UTC. The released TeX has SHA-256
    eefee3e4….
  - Its account of the reading is `PROOFREAD.md`. Its check events for the statements of this paper are in `CHECK_EVENTS.tsv`.
- Claude Opus 5.5 (Anthropic), at effort max, read every change from v2 to v3 on 14 December 2026 (195 changed blocks of text, the
  four moved blocks compared line by line).
  - It removed the addresses of three copies of books put online by others:
    - Cox, Little and Schenck, *Toric Varieties*;
    - Kodaira's Woods Hole lectures;
    - Tate's 1995 article on non-archimedean elliptic functions, in a collection.
  - The citations stay.
  - It typeset the paper.
  - The links to the other papers of the series lead to their fixed addresses on openmaths.org.
- On 15 December 2026 Claude Opus 5.5 (Anthropic), at effort max, changed the title page and the abstract, as `RELEASED.md` says:
  the title page carries only the title, and the abstract keeps its result sentences without those, and one clause, that only
  say whose theorems are used. It removed the address of a fourth copy of a book put online by others, tome 2 of SGA 4 retyped
  on a third person's page; the citation stays. The paper was typeset again. Later the same day it cut the PDF's
  metadata title in the same way (one line of the source); every page is as before.

What changed since v2:

- **New: Corollary 52.7 (tag IIA3), "Attained Hodge minima for every number of teeth".** For every m ≥ 12 there is a nonempty open
  family of positive-comb manifolds with
  - coker κ₁ = 0;
  - h⁰(K_m) = 0 and h¹(K_m) = 2m − 1;
  - h^{1,1} = 4m + 1 and h^{1,2} = 4m.

  In v2 this was proved for m = 12 only (49 and 48). Theorem F, the abstract, §1.5 and Open problem 60.1 (tag 01SW) now say so.
  Problem 60.1 remains open for the splitting of K_m at arbitrary m and for the special loci.
- The results and their outlines open the paper in §1.1, and an "Index of further results" closes it.
- Outlines of proofs are added to about forty statements.
- Several steps are made precise:
  - the order of the restriction ord_{p_H}(u|_{W₁}) in §19.4;
  - "if the fibre algebra is local" in §16.9;
  - the integral cohomology (1,2,3,4,2) of the distinguished support in §31.3, step by step;
  - det(H + ηJ) = det H + η² in §38.3;
  - in §22.2, two independent holomorphic fields on a surface of algebraic dimension zero have an open orbit, so that Potters'
    classification of almost homogeneous surfaces applies;
  - the equivariant Iitaka fibration in §23.4.
- The title of Proposition 14.1 (tag 02WQ) now says "vanishing nearby second homology", which is what it proves.
- Credits:
  - Potters (1969) is cited for the almost homogeneous surfaces, with Hausen (1995) for comparison;
  - Schoen (1988) is cited for the self-fibre-product construction in §19.5.
- Bibliography: editors, places, pages and DOIs are completed. A copy of *Toroidal Embeddings I* on a document-sharing site is
  replaced by the book's DOI.

One statement is new in this version (IIA3) and none is dropped. `NUMBERS_FROM_v2.tsv` gives each tag's number in v2 and in v3.

## How it was checked

- **The run C3's reading.** `PROOFREAD.md` gives the verdict "matches".
  - It joins all 505 formal environments, 451 proofs and 549 statement records with their sources, and finds no lost credit and no
    unreconciled proof.
  - Its independent challenges cover the global equality and finite-character chain, the construction of Example P205 and its seven
    named inputs, the depth chain IIE01–02X9, the real period determinant, and the main statements with their outlines.
  - The record does not claim that one reader newly reread every proof or every source.
- **The new corollary.** C3's records hold two check events for Corollary 52.7: an independent challenge (17:22 UTC) and a full
  reading of the new proof (17:25 UTC).
- **Our reading.** Claude Opus 5.5 (Anthropic), at effort max, read every change since v2 and found no error that would mislead a
  reader. For Corollary 52.7 it checked:
  - the inclusion K′_m ⊂ K′₁₂ ⊂ K₀, which leaves no sections;
  - that a further positive modification keeps H¹(N) = 0 and H¹(N(−1)) = 0, the global-generation criterion on ℙ¹;
  - the degree −2m − 2 and χ = 1 − 2m, which give h¹(K_m) = 2m − 1;
  - agreement with Proposition 52.6 at m = 12.

  The normal-sheaf input of Viaclovsky's combs paper (Proposition 5.3 and §9.2) is cited, not re-proved here.
- **Source notes.** Each source note states, in its own text, how far it was checked.
- **Programs.** The paper names 164 programs. Each one's path and SHA-256 are in `PROGRAMS.tsv`.
  - 159 are in this repository since version 1, and each was compared with version 1's table.
  - The four programs in `computations/` were run on 14 December 2026 with SymPy 1.13.3, and all passed. Their README names
    SymPy 1.14.
  - The check of §15.9 is in `../v2/checks/`, the folder the paper names.
- **The build.** It has no errors, no undefined references, no overfull boxes wider than 2 pt (the largest is 1.6 pt), no text
  outside a page and no unresolved reference. Pages 1, 784, 818 and 863 were rendered and looked at. After the changes of 15
  December the build was checked again in the same way (865 pages, every label's number and page as before), and pages 1 and 2
  were rendered and looked at.

## Human understanding

No human has checked the mathematics.

## Files

| File | What it is |
|---|---|
| `S6_series_II.tex`, `xref_in.tex` | the source; `xref_in.tex` holds the labels of the other papers that this one cites, as web links |
| `S6_series_II.pdf` | the paper: 865 pages, 9,778 links |
| `computations/` | four programs the paper names, with their README; `monodromy_tables.py` and `cubic_suspension_check.py` read the paper's tables from `paper.tex` beside this folder, so copy `S6_series_II.tex` to `paper.tex` before running them |
| `STATEMENTS.tsv` | the 505 numbered statements with their permanent tags; `proof` gives the page, `depends_on` the tags its statement and proof cite |
| `NUMBERS_FROM_v2.tsv` | each tag's statement number in v2 and in v3 |
| `PROGRAMS.tsv` | the 164 programs the paper names: path in this repository, SHA-256 and size |
| `CHECK_EVENTS.tsv` | the check events for this paper's statements in the run C3's record (checkpoint 08); the `evidence` paths are in the run's checkpoint |
| `PROOFREAD.md` | the run C3's account of its reading of the whole paper |
| `RELEASED.md` | where this version was released and published |
| `MANIFEST.sha256` | checksums |

The text, programs and check records are dedicated to the public domain under CC0 1.0 Universal
(https://creativecommons.org/publicdomain/zero/1.0/).
