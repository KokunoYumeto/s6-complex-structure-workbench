# Provenance and checks: Paper II, v2

## Text

AI-authored; none of it was written by a human. The submitter takes responsibility for the veracity of the text.

## How it was produced

This version revises v1 (hexagon:2612.00159, version 1 on Hexagon, 2 December 2026). For the provenance of that text, see
`../v1/PROVENANCE.md`. The paper's own section "Authorship" (Section 1.6, p. 23) states who wrote and checked what, with each
model's setting.

Since v1:

- The editions work of 11 and 12 December 2026.
  - GPT-6.3 Astra (OpenAI), in Codex, at reasoning effort ultra and max, edited the text and read it.
  - The results of §15.9 had been found by GPT-6.2 Astra (OpenAI), in Codex, at reasoning effort ultra, on 23 November 2026.
  - Claude Opus 5.5 (Anthropic), at effort max, checked them, wrote that subsection and Remark 20.7, and arranged the papers.
- GPT-6 Astra (OpenAI), ChatGPT Pro mode, in the run S6_PROOF_AND_PROVENANCE (12 and 13 December 2026, thirteen checkpoints), did
  three things:
  - checked the proofs against their sources;
  - revised and completed arguments;
  - wrote source notes.
- GPT-6 Astra (OpenAI), ChatGPT Pro mode, in the run S6_PROOF_AND_PROVENANCE_C2 (sent on 13 December 2026), revised the paper
  further.
  - This is the text of its checkpoint 8, saved at 00:35 UTC on 14 December 2026. The run's own note calls it "not the finished
    edition", and the run saved nothing after it.
  - Its records are on the branch `unreleased` of this repository, under `pro_returns/S6_PROOF_AND_PROVENANCE_C2/`.
- Claude Opus 5.5 (Anthropic), at effort max, read every change from the text of 13 December to this one on 14 December 2026 (289
  changed blocks).
  - It removed the addresses of four copies of books put online by others; the citations stay:
    - Cox, Little and Schenck, *Toric Varieties*;
    - *Toroidal Embeddings I*;
    - Kodaira's Woods Hole lectures;
    - Tate's 1995 article on non-archimedean elliptic functions, in a collection.
  - It typeset the paper.
  - The links to the other papers of the series lead to their fixed addresses on openmaths.org.
- This version was published on openmaths.org on 14 December 2026, at 15:34 UTC (time corrected on 15 December 2026). The copy there was typeset before the shared
  list of copy addresses grew that evening, so it still printed the Woods Hole and Tate addresses.

What changed since v1:

- **New statements:**
  - Example 1.2 (tag IIA2): without b₁ = b₂ = 0 the local sign fails. A curve of genus two is embedded in its Jacobian, A × ℙ¹ is
    blown up along it, and the central fibre has Euler number −2.
  - Lemma 14.11 (tag IIE01): the Chern defect of a saturated foliation, used in Propositions 14.12 and 14.17.
  - §15.9, Propositions 15.15, 15.17 and 15.18 and Corollaries 15.16, 15.19 and 15.20 (tags E051–E056): the symmetries and conductor
    curves of Example 15.14.
  - Remarks 20.7 and 27.2 (tags E046, E057).
  - Lemma 44.1 (tag IIA1): a family filling the Kuranishi tangent space. It replaces five copies of the same argument.
  - The source notes of §61 (tags IIE02–IIE15), each with its check level. Among them: the odd case of Freedman's classification in
    Peters's article needs the Kirby–Siebenmann invariant.
- **Moved to Paper IV:** Theorem G (tag 03K8), Theorem 39.1 (tag 01RO) and Remark 39.2 (tag 02UH).
- **A claim narrowed (Proposition 32.2, tag 01E2).**
  - In v1, every marked support had a compact realization preserving the central support and all its gluing constants.
  - Now the compact realization preserves the component surfaces and the elliptic gluing maps, but the normal-product constants are
    chosen in the construction. With the prescribed constants, the family exists only over a small punctured disc.
  - No main result depends on the stronger form.
- **A different route in §26.3.** The eigenvalue-one part of the monodromy now comes from Steenbrink's intersection-form theorem
  (1977, Theorem 2), applied to a weighted homogeneous surface.
  - It replaces the route through Varchenko's spectra.
  - Scherk–Steenbrink (1985), Sebastiani–Thom (1971), Steenbrink (1989) and Varchenko (1982) are no longer used; the bibliography
    keeps them.
- **A count repaired in §11.2.** "Only one branch point lies over the singular image point" becomes "at most one … at least one is
  therefore a smooth simple branch point", which is what the count proves.
- **Proofs made explicit:**
  - the duality sequence and shifts of Lemma 25.10;
  - the proof of Proposition 7.21, shortened with Bănică–Stănăşilă's finiteness theorem;
  - the proof of Proposition 11.6, which now uses Artin's approximation theorem of 1968 in the analytic setting;
  - the kernel computations for the space cusp and for the cusp with a line;
  - the six polar points of §16, solved by hand;
  - the injectivity into unitary cohomology;
  - the conductor-normal jets.
- **Theorem 27.1 (tag 01BZ)** opens its proof with the nonnegativity of the local Euler contributions and credits A'Campo where his
  formula enters. Its paragraph crediting Guillot (2019, 2024), Dloussky (2006) and Dloussky–Oeljeklaus–Toma (2003) is kept.
- **Title and introduction.** The title states the Euler-number theorem and names the authors of the theorems the proofs use. A
  subsection, "The human inputs to the proofs", says which source enters which step.
- **Programs.** The program table names its 164 programs by file name. Four new programs are in `computations/`. The check of §15.9
  is in `checks/`, the folder the paper names.
- **Locators.** SGA 4 is cited from Orgogozo's re-typeset edition, whose margins carry the original page numbers, and the
  Ramis–Ruget and Peters locators are corrected.

25 statements are new in this version, and 3 moved to Paper IV. `NUMBERS_FROM_v1.tsv` gives each tag's number in v1 and in v2.

## How it was checked

- **Before checkpoint 8.** GPT-6.3 Astra (OpenAI), in Codex, at reasoning effort max, read the whole edited text on 12 December 2026,
  and Claude Opus 5.5 (Anthropic), at effort max, read every change made after that on 13 December 2026.
- **Our reading.** Claude Opus 5.5 (Anthropic), at effort max, read every changed block of checkpoint 8 and found no change that
  would mislead a reader. Among the steps it checked:
  - Example 1.2;
  - the bielliptic exclusion and the residues;
  - the component formula r = 2g + s − 1 + t′ − b₁(Y);
  - the kernel computations;
  - the Steenbrink route of §26.3;
  - the six polar points (the roots of 25q² + 50q − 2 are −1 ± 3√3/5);
  - the polarization in Mumford's (6.7) with B = [[2, −1], [−1, 2]];
  - the comparison with Yoshihara's Example 2.3(1);
  - the determinant formula of Proposition 32.2, which vanishes at some radius for b⁽²⁾ = −i and is positive for b⁽²⁾ = i;
  - the proof of Lemma 44.1.
- **The four new programs** in `computations/` were run on 14 December 2026 with SymPy 1.13.3, and all passed. Their README names
  SymPy 1.14.
- **The runs' source readings.** The runs' records hold their readings of the sources, among them Fujimoto (1988), Theorem 2.1 and
  its proof, Theorem 2.8(1) and Corollary 2.10, and Mumford (1972), §6. We did not check these locators against the sources
  ourselves.
- **§15.9** was checked by Claude Opus 5.5 at effort max on 11 December 2026 against the data printed in the proof of Example 15.14,
  by hand and by `checks/II_P205_symmetries_check.py`.
- **Source notes.** Each source note states, in its own text, how far it was checked.
- **Later reading.** Version 3 (`../v3/`) was read again in full by the run S6_PROOF_AND_PROVENANCE_C3.
- **The build.** It has no errors, no undefined references, no overfull boxes wider than 2 pt (the largest is 1.6 pt), no text
  outside a page and no unresolved reference. Pages 23, 248 and 719 were rendered and looked at.

## Human understanding

No human has checked the mathematics.

## Files

| File | What it is |
|---|---|
| `S6_series_II.tex`, `xref_in.tex` | the source; `xref_in.tex` holds the labels of the other papers that this one cites, as web links |
| `S6_series_II.pdf` | the paper: 859 pages, 9,772 links |
| `computations/` | four programs the paper names, with their README; `monodromy_tables.py` and `cubic_suspension_check.py` read the paper's tables from `paper.tex` beside this folder, so copy `S6_series_II.tex` to `paper.tex` before running them |
| `checks/II_P205_symmetries_check.py` | the check of §15.9 (every line it prints should begin with `ok`) |
| `STATEMENTS.tsv` | the 504 numbered statements with their permanent tags; `proof` gives the page, `depends_on` the tags its statement and proof cite |
| `NUMBERS_FROM_v1.tsv` | each tag's statement number in v1 and in v2 |
| `PROGRAMS.tsv` | the 164 programs the paper names: path in this repository, SHA-256 and size |
| `PUBLISHED.md` | where this version was published |
| `MANIFEST.sha256` | checksums |

The text, programs and check records are dedicated to the public domain under CC0 1.0 Universal
(https://creativecommons.org/publicdomain/zero/1.0/).
