# Provenance and checks: Paper III, v2

## Text

AI-authored; none of it was written by a human. The submitter takes responsibility for the veracity of the text.

## How it was produced

This version revises v1 (hexagon:2612.00163, version 1 on Hexagon, 2 December 2026). For the provenance of that text, see
`../v1/PROVENANCE.md`. The paper's own section "Authorship" (Section 1.5, p. 18) states who wrote and checked what, with each
model's setting.

Since v1:

- The editions work of 11 and 12 December 2026. GPT-6.3 Astra (OpenAI), in Codex, at reasoning effort ultra and max, edited the text
  and read it; Claude Opus 5.5 (Anthropic), at effort max, arranged the papers.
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
- Claude Opus 5.5 (Anthropic), at effort max, read every change from the text of 13 December to this one on 14 December 2026 (115
  changed blocks).
  - It typeset the paper. The links to the other papers of the series lead to their fixed addresses on openmaths.org.
  - The addresses of copies of books and articles put online by others are not printed (the citations stay), as the shared list
    had them on 15 December: Cartan and Eilenberg's *Homological Algebra*, Lee's *Introduction to Smooth Manifolds*, the English
    translation of Seifert and Threlfall's textbook (in two entries), Toda's *Composition Methods in Homotopy Groups of Spheres*, and
    Tate's 1995 review of non-archimedean elliptic functions.
- Where it was published: on openmaths.org, on 14 December 2026, at 15:34 UTC; typeset again there that evening and on 15 December
  as the list of addresses grew.
- On 15 December 2026 Claude Opus 5.5 (Anthropic), at effort max, changed the title page, the abstract and the PDF's metadata title,
  and nothing else, as `PUBLISHED.md` says: the title page and the metadata title carry only the title, and the abstract keeps its
  result sentences word for word, without the sentences that only say whose theorems are used. The introduction names those inputs at their exact locators.

What changed since v1:

- **Title.** v1: "III. Maps and the resulting manifolds"; v2: "III. Twelve marked elliptic profiles admit unbounded sphere
  multiplicities". The abstract and the introduction lead with the classification of the twelve, four and five profiles and say
  which questions it answers: Viaclovsky's Question (4) and the stated sector of Engel's Remark 8.5. A paragraph says what the marked
  models are: the count of 59 is a count of marked patterns, not of diffeomorphism types, as every filling satisfying the sphere
  conditions is diffeomorphic to the six-sphere.
- **New statements.**
  - Remark 4.20 (tag E047): Wang's threefold.
  - Lemma 12.6 (tag IIIJ01): the remaining type-II marked profile 49/II, realized by a rational elliptic surface with fibres II, IV*
    and I₂ and a section of height 1/6.
  - Lemmas 12.14 to 12.20 (tags IIIJ02 to IIIJ08): the twofold star caps and their first boundary map; the marked cochain comparisons
    for the twofold star caps, the finite good-reduction caps and the original divisor caps; the marked additive comparison for the
    weight-one Mumford caps at all twenty-nine weighted markings; the component-orbit and smooth comparisons in the eight extra cases
    (rows 45, 47, 55 and 56); the reciprocal divisor map and its full boundary marking.
- **A claim narrowed, and a gap filled: the Euler number of a Mumford cap.** The earlier text asserted χ(U) = 2Σzᵢ for every smooth
  Mumford filling. The proof now gives what holds: every ray has positive height, a regular cone projects to a triangle of area
  1/(2h₁h₂h₃) ≤ 1/2, hence χ ≥ 2Σzᵢ, with equality for fans of height one. Restriction for an arbitrary periodic fan, which used an
  unproved symmetry of the fan, now goes through a common regular refinement with the standard fan (Danilov's subdivision and his
  properness criterion). The classification of the twelve, four and five profiles, the 164 cap patterns and the 59 sphere patterns are
  unchanged, and no main result falls.
- **Repairs.**
  - The smooth chart at the fixed core: the normal coordinate there is now the polynomial Hopf map h, with |h(z)| = |z|²; the radial
    coordinate, with |𝓗(z)| = |z|, is used only on punctured collars. The earlier charts were not smooth at the core.
  - The stabilization sign: ν′ ↦ ±2ν, with a sign that depends on how Toda's and Adams's orientations compare. The earlier text fixed
    a sign it had not proved; both signs send 6ν′ to 12ν, the element of order two, so the conclusion stands. Adams's invariant now
    gives e(12ν) = 1/2 directly from his Example 7.17.
  - The sign of the section's normal frame in the cap Euler index; the end result is unchanged.
- **Arguments made explicit.** The strong deformation retraction of the central tube; the hypotheses for embedding a two-sphere in a
  six-ball; the integral quotient coordinates and their primitivity modulo q; the seams, by a construction with the same slope at both
  ends; the smoothing of the quotient onto S⁵. The finite good-reduction comparison now proves why the covered family is a family of
  tori (Ulmer and Urzúa's exact sequence, Engel's linearization, Grauert's base change) and derives the divisor character and the
  integral normal-path correction.
- **Credit.** The introduction names the human inputs at their exact locators: Kodaira, Oguiso and Shioda, Mumford, Toda, Adams, Liu
  and Rollenske, Yang, Waldhausen, Michèle Raynaud (SGA 1, Exposé XII), Cartan, Thomas, Kaplan, Barden, Haefliger, Zhubr, Andrus, Wall
  (through Barden, Hambleton and Su), Borel and Serre, and Baues. The divisor-to-section map is credited to Shioda's own paper (Theorem
  1.3 and §5); Yang is cited for the inputs used (Theorem 7.8 and Lemma 7.10). New entries: Danilov (1978), Xu (2012), and Lee (2013)
  for Whitney approximation, cited instead of proved again. The Threefold Explorer backend is cited at a fixed commit. No cited work is
  dropped.
- **Source notes** (Section 28, tags IIIE01 to IIIE09), each with its check level: Debray and Gunningham, Andrus (two local formula
  corrections, which leave his theorem as it is), Zhubr's rank convention, Barden, Kas, tom Dieck, Fukae, and the sign of the
  Threefold Explorer backend's base-line clutch (which does not change the twenty-nine weight-one comparisons). The appendix of source
  corrections also records a misprint in the proof of Adams's Theorem 7.16 (*On the groups J(X) IV*, p. 52: "r = 4s" where r = 4s − 1
  is meant), read on the page images by two readers, GPT-6 Astra (OpenAI), ChatGPT Pro mode.
- **Programs.** The program table (Section 29) names 194 programs: 182 in this repository since version 1, at the paths and with the
  checksums of version 1's table, and twelve new ones in `computations/`, with their README.

9 statements are new in this version, and every statement of v1 is still here under its tag. `NUMBERS_FROM_v1.tsv` gives each tag's
number in v1 and in v2.

## How it was checked

- **Before checkpoint 8.** GPT-6.3 Astra (OpenAI), in Codex, at reasoning effort max, read the whole edited text on 12 December 2026,
  and Claude Opus 5.5 (Anthropic), at effort max, read every change made after that on 13 December 2026. The long integral
  calculations in the proofs of Lemmas 12.15 to 12.20 and of the finite good-reduction comparison were read for structure, statement
  and credit; their matrices were not recomputed.
- **Our reading of checkpoint 8.** Claude Opus 5.5 (Anthropic), at effort max, read every changed block on 14 December 2026 and found
  no change that would mislead a reader. Among the steps it checked:
  - the stabilization sign, and Adams's invariant e(12ν) = 1/2;
  - the smoothing of the quotient onto S⁵ (ρ′ > 0 on (0, 1), the two squared norms sum to 1, the inverse as stated);
  - the area formula |det| / (2h₁h₂h₃) and the inequality χ ≥ 2Σzᵢ;
  - the determinant bound v₂h₁ − v₁h₂ ≥ h₁ + h₂ for rank-one fans, and the consequences for fans of index one;
  - the strong deformation retraction;
  - the embedding hypotheses (6 > 2·2 − 0 and 12 > 9);
  - the minors argument modulo q for the quotient coordinates;
  - the seam construction.
- **The twelve programs** in `computations/` were run on 14 December 2026 against this text, and all passed:
  three_family_marking_check, marked_profile_arithmetic_check (54 checks), classification_arithmetic_check (243/243),
  fundamental_group_lattice_check (441/441), sphere_pattern_check (1,807), weighted_profile_matrix_check (717),
  vertical_correction_presentation_check (97/97), residual_character_check (27/27), weighted_os45_check (480/480),
  os49_integral_check (87/87), independent_sphere_pattern_check (1,527 assertions: 172 natural rows, 164 patterns, 162 coprime, 59
  spheres) and independent_involution_check (375 assertions). Two of them, vertical_correction_presentation_check and
  weighted_os45_check, need SymPy 1.14 or later: under SymPy 1.13.3 they cannot import `smith_normal_decomp`. The README does not say
  so, and it names the run's working folders (`/root/i_arithmetic_edit`, `/root`) where it means who wrote the programs; the paper
  (Section 29) says they were written and run by GPT-6 Astra (OpenAI), ChatGPT Pro mode, and that the two whose names begin with
  `independent_` were written by a separate reader.
- **Source notes.** Each source note states, in its own text, how far it was checked.
- **The build.** It has no errors, no undefined references, no overfull boxes wider than 2 pt and no unresolved reference; 787
  pages. Pages 1 and 2 were rendered and looked at after the change of 15 December.
- The check records of v1 (`../v1/CHECK_EVENTS.tsv`) concern the statements in the form they had in v1. The statement-level records
  of the runs are on the branch `unreleased`, not in this folder.

## Human understanding

No human has checked the mathematics.

## Files

| File | What it is |
|---|---|
| `S6_series_III.tex`, `xref_in.tex` | the source; `xref_in.tex` holds the labels of the other papers that this one cites, as web links |
| `S6_series_III.pdf` | the paper: 787 pages, 5,406 links |
| `computations/` | the twelve programs that are new in this version, with their README; they read the manuscript beside the folder (copy `S6_series_III.tex` to `paper.tex` there) or the path given to them |
| `STATEMENTS.tsv` | the 258 numbered statements with their permanent tags; `proof` gives the page, `depends_on` the tags its statement and proof cite |
| `NUMBERS_FROM_v1.tsv` | each tag's statement number in v1 and in v2 |
| `PROGRAMS.tsv` | the 194 programs the paper names: path in this repository, SHA-256 and size |
| `PUBLISHED.md` | where this version was published |
| `MANIFEST.sha256` | checksums |

The text, programs and check records are dedicated to the public domain under CC0 1.0 Universal
(https://creativecommons.org/publicdomain/zero/1.0/).
