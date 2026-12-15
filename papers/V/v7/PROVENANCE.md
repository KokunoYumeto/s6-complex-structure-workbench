# Provenance and checks: Paper V, v7

## Text

AI-authored; none of it was written by a human. The submitter takes responsibility for the veracity of the text.

## How it was produced

This version revises v5 (hexagon:2611.00742, version 6 on Hexagon, 13 December 2026); for the provenance of that text see
`../v5/PROVENANCE.md`. There is no v6 in this repository: openmaths.org numbered this text after Hexagon's version 6, which is v5
here. The paper's own section "Authorship" states who wrote and checked what, with each model's setting.

Since v5:

- GPT-6 Astra (OpenAI), ChatGPT Pro mode, in the run S6_PROOF_AND_PROVENANCE_C2, revised the paper.
  - The run was sent on 13 December 2026 and continued from the first run's checkpoint 13.
  - This is the text of its checkpoint 8, saved at 00:35 UTC on 14 December 2026. The run's own note calls it "not the finished
    edition", and the run saved nothing after it.
  - The run S6_PROOF_AND_PROVENANCE_C3 (GPT-6 Astra (OpenAI), ChatGPT Pro mode) carried this text unchanged to its own checkpoint 8
    (14 December 2026): with the addresses below removed, the two are the same line for line.
  - The records of both runs are on the branch `unreleased` of this repository, under `pro_returns/`.
- Claude Opus 5.5 (Anthropic), at effort max, read every change from v5 to this text on 14 December 2026 (33 changed blocks).
  - It removed the addresses of six copies of books put online by others, as the shared list had them on 15 December: Freudenthal's
    *Selecta* and the *Topological Library* on Ranicki's page, tome 2 of SGA 4 retyped on a third person's page, Cox, Little and
    Schenck's *Toric Varieties*, Thurston's notes and Weibel's *An Introduction to Homological Algebra*. The citations stay.
  - It typeset the paper. The links to the other papers of the series lead to their fixed addresses on openmaths.org.
- Where it was published: on openmaths.org, on 14 December 2026, at about 16:08 UTC; typeset again there that evening and on 15
  December as the list of addresses grew.
- On 15 December 2026 Claude Opus 5.5 (Anthropic), at effort max, changed the title page and the abstract, and nothing else, as
  `PUBLISHED.md` says: the title page carries only the title, and the abstract keeps its result sentences word for word, without the
  sentences, and one clause, that only say whose theorems are used. Every author they named is credited in the text. Later the
  same day it cut the PDF's metadata title in the same way (one line of the source); every page is as before.

What changed since v5, as read on 14 December:

- **Title.** v5: "V. Complex structures on a connected sum of four quaternionic projective planes"; v7: "V. Complex structures on
  Mandal's minimal connected sum and an abelian analogue of Engel's lifted-translation question".
- **Gaps filled.**
  - The Kuhn-filling lemma (tag PV13), now placed before its first use: the deck classes come from the principal ℤⁿ-cover given by
    the period action before the quotient, whose transition cocycles restrict to them on a smooth fibre, and the basis is defined as
    dual to the marked homology basis.
  - The specialization image of the collapse: the argument on a filtered map is replaced. The displayed classes specialize, their
    products form an integral basis of the invariant lattice, and the image is the whole invariant lattice, of ranks
    (1, 3, 9, 9, 9, 3, 1); primitivity follows by duality.
  - The analytic boundary obstruction: Catanese's theorem, along a chain of discs in the connected regular base, makes every regular
    fibre a complex three-torus, and Grauert's base change gives a rank-three bundle of closed relative one-forms on the whole regular
    base. The chain of discs is explicit.
  - The critical image: the fibre multiplicity is constant along each horizontal curve, and the multiplicities 5, 4 and 1 separate
    the three curves.
  - An outline of the proof of the diffeomorphism classification of Wall, Kramer and Stolz; the opening of Section 18 says what the
    results of Winter, Whitehead, Vogel and Milnor are used for.
- **Credit.** A new paragraph and entry on Du, Guo, Kusakabe and Xie, "Oka geometry of complex six-spheres": what they prove, and how
  the realization here differs. The citations of their pp. 74–85 and 95 stay with their version 1, as those sections are absent from
  version 2. Alarcón and Forstnerič are named in the text, with separate locators for the two results used. SGA 4 (Saint-Donat) is
  cited in Orgogozo's retyped edition.
- **Source notes.** New: Demailly and Păun (2004), proof of Theorem 3.4. The pullback of a closed (1,1)-current by composing local
  potentials needs the potential not to be identically −∞ on a component; a counterexample is given, and the dominant modifications
  of their Theorem 3.4 satisfy the qualification, so the conclusion stands. Notation corrections in Kramer and Stolz (pp. 182 and
  184).
- **Program.** `computations/central_E2_complement_basis.py` (new, §23.3).

Every statement of v5 is still here under its tag, and none is new. `NUMBERS_FROM_v5.tsv` gives each tag's number in v5 and in v7.

## How it was checked

- **Our reading.** Claude Opus 5.5 (Anthropic), at effort max, read every changed block on 14 December 2026 and found no change that
  would mislead a reader. Among the steps it checked:
  - the cocycle identity q_S(λ+μ) = q_S(λ) + q_S(μ) + λᵗSμ, and the Chern form of the metric in the Kuhn-filling lemma;
  - the invariant basis of the specialization image, with a SymPy program of its own: in every degree the displayed basis is
    invariant, its rank is the dimension of the kernel, and it is saturated (all Smith factors 1); ranks (1, 3, 9, 9, 9, 3, 1);
  - the radius inequality of the chain of discs;
  - the counterexample of the Demailly–Păun note: T = ω + 2π[z₂ = 0] is a Kähler current whose composed potential is −∞;
  - the entry for Du, Guo, Kusakabe and Xie, against the arXiv record (title, authors, and the dates and sizes of versions 1 and 2).
- **The program.** `computations/central_E2_complement_basis.py` was run on 14 December 2026 (Python 3.13, SymPy 1.13.3): PASS, 144
  checks. Its README names a requirements file and an output file that the run did not save.
- **Source notes.** Each source note states, in its own text, how far it was checked.
- **The build.** It has no errors, no undefined references, no overfull boxes wider than 2 pt and no unresolved reference; 205
  pages, every label's number and page as in the build of 14 December. Pages 1 and 2 were rendered and looked at after the change of
  15 December.
- The check records of v4 (`../v4/CHECK_EVENTS.tsv`) concern the statements in the form they had in v4. The statement-level records
  of the runs S6_PROOF_AND_PROVENANCE_C2 and C3 are on the branch `unreleased`, not in this folder.

## Human understanding

No human has checked the mathematics.

## Files

| File | What it is |
|---|---|
| `S6_series_V.tex`, `xref_in.tex` | the source; `xref_in.tex` holds the labels of the other papers that this one cites, as web links |
| `S6_series_V.pdf` | the paper: 205 pages, 2,395 links |
| `computations/` | the program the paper names in §23.3, with its README |
| `STATEMENTS.tsv` | the 120 numbered statements with their permanent tags; `proof` gives the page, `depends_on` the tags its statement and proof cite |
| `NUMBERS_FROM_v5.tsv` | each tag's statement number in v5 and in v7 |
| `PUBLISHED.md` | where it was published |
| `MANIFEST.sha256` | checksums |

The text, programs and check records are dedicated to the public domain under CC0 1.0 Universal
(https://creativecommons.org/publicdomain/zero/1.0/).
