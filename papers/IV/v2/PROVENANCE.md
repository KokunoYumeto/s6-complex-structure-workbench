# Provenance and checks: Paper IV, v2

## Text

AI-authored; none of it was written by a human. The submitter takes responsibility for the veracity of the text.

## How it was produced

This version revises v1 (hexagon:2612.00165, version 1 on Hexagon, 2 December 2026). For the provenance of that text, see
`../v1/PROVENANCE.md`. The paper's own section "Authorship" (Section 1.5, p. 20) states who wrote and checked what, with each
model's setting.

Since v1:

- The editions work of 11 and 12 December 2026.
  - GPT-6.3 Astra (OpenAI), in Codex, at reasoning effort ultra and max, edited the text and read it. Fourteen long arguments were
    divided into named lemmas.
  - Claude Opus 5.5 (Anthropic), at effort max, arranged the papers. Theorem H (tag 03K8), Theorem 11.1 (tag 01RO) and Remark 11.2
    (tag 02UH) moved here from Paper II.
  - Two sections left the paper on 11 December, after a reading by Gemini 4 Neon (Google), at extra high effort: Section 23, with
    Proposition 23.1 (tag 03M4), and Section 25, with Open problem 25.1 (tag 03LJ). No result uses them; Theorem 30.10 (tag 02TI)
    proves the selected nodal return from its own common fan. The paper points to them, and they are in `moved_out/`.
- GPT-6 Astra (OpenAI), ChatGPT Pro mode, in the run S6_PROOF_AND_PROVENANCE (12 and 13 December 2026, thirteen checkpoints), did
  three things:
  - checked the proofs against their sources;
  - revised and completed arguments;
  - wrote source notes.
- GPT-6 Astra (OpenAI), ChatGPT Pro mode, in the run S6_PROOF_AND_PROVENANCE_C2 (sent on 13 December 2026), revised the paper
  further.
  - This is the text of its checkpoint 8, saved at 00:35 UTC on 14 December 2026. The run's own note calls it "not the finished
    edition", and the run saved nothing after it.
  - The run S6_PROOF_AND_PROVENANCE_C3 (GPT-6 Astra (OpenAI), ChatGPT Pro mode) carried this text unchanged to its own checkpoint 8
    (14 December 2026).
  - The records of both runs are on the branch `unreleased` of this repository, under `pro_returns/`.
- Claude Opus 5.5 (Anthropic), at effort max, read every change from the text of 13 December to this one on 14 December 2026 (248
  changed blocks).
  - It typeset the paper. The links to the other papers of the series lead to their fixed addresses on openmaths.org.
  - The addresses of copies of books and articles put online by others are not printed (the citations stay), as the shared list
    had them on 15 December: Cartan and Eilenberg's *Homological Algebra*, Kodaira's Woods Hole lectures, Milnor's 1959 Princeton
    notes *Differentiable manifolds which are homotopy spheres*, Milnor's *Topology from the Differentiable Viewpoint*, and Tate's 1995
    review of non-archimedean elliptic functions.
- Where it was published: on openmaths.org, on 14 December 2026, at about 16:08 UTC (from 15:34 UTC the page had carried the text of
  13 December); typeset again there that evening and on 15 December as the list of addresses grew.
- On 15 December 2026 Claude Opus 5.5 (Anthropic), at effort max, changed the title page, the abstract and the PDF's metadata title,
  and nothing else, as `PUBLISHED.md` says: the title page and the metadata title carry only the title, and the abstract keeps its
  result sentences word for word, without the sentences that only say whose theorems are used. The introduction keeps every credit those sentences gave. Jin's credit to Kreck,
  for the twisted Â-genus and the rank-one spin bordism calculation (Kreck 2009, §§2 and 8), is on p. 7 and in the table on p. 20;
  Remark 34.1 (p. 1930) gives a direct verification of the rank-one calculation and records Kreck's 2011 correction.

What changed since v1:

- **Title.** v1: "IV. Smooth monodromy in the group of homotopy seven-spheres"; v2: "IV. All twenty-eight Kervaire–Milnor classes
  from Engel's cusp fans and Jin's transfer to the Eells–Kuiper invariant".
- **A correction of our own text: the rank-two specialization theorem (tag 01UU).** It called the cross class the Chern class of a
  holomorphic Cartier line for arbitrary units, which is false: for u₄ = e^(−2π) and τ₂ = τ₁ + i the class is not of type (1,1). The
  line is now transported as a topological complex line, and the integral specialization statement stands.
- **Claims narrowed to what their proofs give.**
  - Theorem 10.13 (tag 02SK), the ordinary additive caps: the cap maps exist for each root order m in its listed range (for example
    m = 4l + 3 in the III* sector), not for every m > 0 prime to n. The return calculations use the listed ranges.
  - The coefficients retained for a selected nodal fibre in the E6 + A1 form: r ≠ 0 and A² ≠ 9r, 12r, or r = 0 and A ≠ 0.
  - The smooth-site cap restriction names its data: the ten source profiles in lattice rows OS45, OS47, OS55 and OS56, with
    d = 1/h(G) ∈ {8, 14, 20, 30}.
- **A refuted statement stated precisely.** The catalogue statement 02SW is still marked false, now with its exact form, and Persson,
  Miranda, and Oguiso and Shioda are credited in its outline.
- **Gaps filled and arguments made explicit.** An overview of the main proof; Kauffman and Krylov's relative extension; the
  conventions D⁷ ∪_Φ (−D⁷) and Jin's reversed mapping torus, giving the summands Σ_Φ and −Σ_Φ; the parameter monodromy with orientation
  and cohomology, and the equivariant smoothing of a path; AC26's closed-tube retraction (its Lemmas 7.5 to 7.9), so that the fixed
  sphere's primitive class cannot bound; the bounded toric units through a prescribed unitary transport; the smooth Hopf coordinate at
  the core; the based class S³ → SO(3) and the rotation loop; the transfer stated with Jin's seam, [λ(f)] = [A(f)]₂₈ with
  A = (4k − ℓ)/24; the pair sequences through excision and Lefschetz duality, with H₂(P) free; a line-lift argument; the compact
  collision contribution (−63, 453), of index −235/8, with its component table. Long statements were split into numbered parts without
  change of content, and outlines state their conclusion first.
- **Integer certificates.** Rank and Smith-factor certificates by explicit minors for claims of §§3.1, 4.3 and 5, and a table of 21
  permutation witnesses.
- **Credit.**
  - Where a deformation jointly smooth in the parameters is needed, Li and Watts's smooth strong deformation retraction (Theorem 1.5 of
    arXiv:0912.2877v2) is credited; the earlier text had attributed this to Smale's Theorem 6, which gives a continuous one. Smale's
    Theorem A stays cited where it is used.
  - The spin^c coboundary formulas are credited to Kreck and Stolz (1991, (2.4) and (2.7)), beside Jiang and Crowley and Nordström;
    Kauffman and Krylov where their injection enters; Oguiso and Shioda's Lemmas 5.2 and 5.3; Satriano's Corollary 1.8, used over the
    complex numbers. AC26 is cited with Lemmas 7.5 to 7.9 and their proofs. No cited work is dropped.
- **Source notes** (Section 34, tags IVE01 to IVE14), each with its check level: Kreck's correction and the rank-one spin bordism;
  Miller's pairing paper (five local corrections); Tate's expansion; Cox's author version; a Mordell–Weil torsion criterion; Takase's
  author version; the complex Smale calculation; the surface classification table; the parity in Kodaira's sixth class; the
  lifted-link formulas; tameness in the stability examples; the hyperbolic subspace in Atiyah and Singer's signature additivity; the
  completeness of a horizontal connection in Wolf (1964), whose Corollary 2.5(iii) fails (a counterexample is given; Corollary 2.4,
  for proper maps, is what the paper uses); and two local slips in Li and Watts's proof.
- **Programs.** The program table (Section 33) names 217 programs: 209 in this repository since version 1, at the paths and with the
  checksums of version 1's table; one more in this repository; and seven of a new replay suite for the reconstruction of Theorem K107,
  which the paper places at `review/IV/C2_K107_replay/` and which is in `computations/C2_K107_replay/` here. The suite replaces a
  historical wrapper whose six producer files are absent, as the paper says.

183 tags are new to this paper: the three that moved from Paper II, the fourteen source notes, and 166 statements of the editions work
and the runs, most of them lemmas of the divided arguments, among them Theorems 29.8 and 29.9 on the returns of the positive-diagonal
OS49 family. Of the 232 statements of v1, 230 are still here under their tags; the other two are in `moved_out/`. `NUMBERS_FROM_v1.tsv`
gives each tag's number in v1 and in v2.

## How it was checked

- **Before checkpoint 8.** GPT-6.3 Astra (OpenAI), in Codex, at reasoning effort max, read the whole edited text on 12 December 2026,
  and Claude Opus 5.5 (Anthropic), at effort max, read every change made after that on 13 December 2026: the changes of checkpoint 10
  in full, and those of checkpoints 11 to 13 for statement, credit, structure and language.
- **Our reading of checkpoint 8.** Claude Opus 5.5 (Anthropic), at effort max, read all 248 changed blocks on 14 December 2026 and found
  no change that would mislead a reader. Among the steps it checked:
  - the values d = 8, 14, 20, 30 (rank-one torsion-free Mordell–Weil gives h = 1/det T, and A7, A6 + A1, A4 + A3, A4 + A2 + A1 have
    determinants 8, 14, 20 and 30);
  - A_n = −KL·n(n − 1) mod 28, and 8 + 48 + 300 = 356 ≡ 20 (mod 28);
  - the parabolic dimension 12 − 5 − 5 = 2;
  - Li and Watts's Theorem 1.5, against the compiled source of arXiv:0912.2877v2, and the entry's journal reference and DOI;
  - Wolf's Corollary 2.5 and its counterexample, against pp. 65–67 of the paper.
- **The certificates**, with exact arithmetic (SymPy) from the matrices printed in the paper: the rank certificate of §3.1 (18/18), the
  parabolic certificates of §4.3 (every identity holds, reading a braid word as a composition with its rightmost letter acting first,
  which the paper does not state), the Smith certificates of §5 (40/40), and the 21 permutation witnesses (all hold; the three
  excluded candidates give x = −1).
- **The replay suite** was run against this text on 14 December 2026 (Python 3.13, SymPy 1.13.3). Every printed count is reproduced:
  reconstruct_common_new.py --positive-order (1,236 regular cones, height 24, weight 51), reconstruct_ends_new.py (the three ends),
  check_period_bounds_and_units.py (22,270 checks), check_fixed_faces_new.py (76,007 checks), reconstruct_normals_new.py (115,457
  checks), challenge_lower_doubles_new.py (149 checks) and printed_classes.py (921 checks: 16 rows, 83 directed steps).
- **Source notes.** Each source note states, in its own text, how far it was checked.
- **The build.** It has no errors, no undefined references, no overfull boxes wider than 2 pt and no unresolved reference; 1949
  pages, every label's number and page as in the build of 14 December. Pages 1 and 2 were rendered and looked at after the change of 15
  December.
- The check records of v1 (`../v1/CHECK_EVENTS.tsv`) concern the statements in the form they had in v1. The statement-level records
  of the runs are on the branch `unreleased`, not in this folder.

## Human understanding

No human has checked the mathematics.

## Files

| File | What it is |
|---|---|
| `S6_series_IV.tex`, `xref_in.tex` | the source; `xref_in.tex` holds the labels of the other papers that this one cites, as web links |
| `S6_series_IV.pdf` | the paper: 1949 pages, 16,865 links |
| `computations/C2_K107_replay/` | the replay suite, with its README and receipt (the paper's `review/IV/C2_K107_replay/`). Run it from that folder: four of its programs import `reconstruct_ends_new` from beside them. Its large outputs are not included; the programs write them again in a few minutes |
| `moved_out/` | the two sections that left the paper on 11 December 2026, to which it points |
| `STATEMENTS.tsv` | the 413 numbered statements with their permanent tags; `proof` gives the page, `depends_on` the tags its statement and proof cite |
| `NUMBERS_FROM_v1.tsv` | each tag's statement number in v1 and in v2 |
| `PROGRAMS.tsv` | the 217 programs the paper names: path in this repository, SHA-256 and size |
| `PUBLISHED.md` | where this version was published |
| `MANIFEST.sha256` | checksums |

The text, programs and check records are dedicated to the public domain under CC0 1.0 Universal
(https://creativecommons.org/publicdomain/zero/1.0/).
