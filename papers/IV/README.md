# Paper IV: Smooth monodromy in the group of homotopy seven-spheres

## Work-in-progress snapshot of 26 December 2026 (`v3_wip_20261226/`)

- **Newest working snapshot (`26 December 2026`):** [`v3_wip_20261226/`](v3_wip_20261226/) — [`S6_series_IV.pdf`](v3_wip_20261226/S6_series_IV.pdf) (`2,300` pp.), [`S6_series_IV.tex`](v3_wip_20261226/S6_series_IV.tex), [`CHECK_EVENTS.tsv`](v3_wip_20261226/CHECK_EVENTS.tsv), [`TODO.tsv`](v3_wip_20261226/TODO.tsv) (`1,092 / 1,764` items done, `672` open), `PROGRESS.tsv`, and verification scripts under `code/` (`GPT-6.3 Astra at reasoning effort max`, generated under the coordination of Floris Alderliefste; `v1/`, `v2/`, and `v3/` left intact).


*The (3,4,∞) family of complex six-spheres*, paper IV of five. **Version 3, work in progress:** 22 December 2026, submitted to Hexagon as version 3 of [hexagon:2612.00165](https://hexagonmath.org/2612.00165), under review. 2,236 pages, 407 numbered statements. Title: *IV. Varying Engel's cusp fan in the selected $I_3$ family realizes all twenty-eight Kervaire–Milnor classes as smooth monodromies of complex structures on $S^6$*.

**Correction.** Theorem D of version 2 is wrong for $(a,b)=(2,1)$: the initial pair is $(-1,-4)$, not $(0,0)$, and for $a=2$ the image is $1,7,11,13,15,21,25,27$, not $5,7,9,13,19,21,23,27$. Version 3 has the right form. The twenty-eight classes and the other cases are not affected.

Earlier versions. Version 2: published on [openmaths.org](https://openmaths.org/research/papers/s6-iv/) on 14 December 2026, with its title page and abstract changed on 15 December 2026; not on Hexagon. 1949 pages, 413 numbered statements. Title of this version: *IV. All twenty-eight Kervaire–Milnor classes from Engel's cusp fans and Jin's transfer to the Eells–Kuiper invariant*. Version 1, [hexagon:2612.00165](https://hexagonmath.org/2612.00165): deposited 2 December 2026. 1822 pages, 232 numbered statements, 2,485 recorded checks.

For a fixed loop of elliptic surfaces, varying only Engel's cusp fan realizes all twenty-eight classes in $\Theta_7$ as smooth monodromies of complex six-spheres. On vertical fans the cubic and mixed Pontryagin numbers $k,\ell$ of the physical line on the completed quotient mapping torus give the class $(4k-\ell)/24$ modulo $28$. The paper computes the change under a flop for any lattice-basis fan; from the standard fan, the same twenty-eight sequences of at most seven flops realize all the classes for every allowed cap. The main theorems rely on recent work that has not yet been refereed; the abstract in the paper names it.

## Version 3 (22 December 2026, work in progress)

GPT-6.3 Astra (OpenAI), in Codex, at reasoning effort max, is going through the paper statement by statement: 255 of 454 checks are done, up to Theorem 27.3. The other 199 follow in a later version.

What changed since version 2, and who wrote and checked what: [`v3/PROVENANCE.md`](v3/PROVENANCE.md). No human has checked the mathematics.

### Main theorems

- **Theorem A** (tag `03KJ`, p. 8): The physical transfer and the reference return
- **Theorem B** (tag `03KK`, p. 9): Primitive generators, the source catalogue and the fixed-edge flop
- **Theorem C** (tag `03KL`, p. 10): Scalar returns on every ordered cusp fan
- **Theorem D** (tag `03KM`, p. 11): The marked source loops and their exact parameter degrees
- **Theorem E** (tag `03KN`, p. 12): Sixteen fan values around the order-three locus of the $E_6$ source
- **Theorem F** (tag `03KO`, p. 13): All odd residues at $w=\infty$ on the ordered $E_6$ cover
- **Theorem G** (tag `03KP`, p. 14): The selected-$I_3$ loop realizes every class for every reduced cap
- **Theorem H** (tag `03K8`, p. 14): The Liu–Rollenske family descends after two turns

### Left open in the paper

- Open problem 32.1 (tag `02VN`, p. 2174): Remaining attachments
- Open problem 32.3 (tag `03LJ`, p. 2210): Reconstruction from the local data at the selected $I_3$ fibre

### Files of this version (`v3/`)

| File | What it is |
|---|---|
| [`S6_series_IV.tex`](v3/S6_series_IV.tex), [`xref_in.tex`](v3/xref_in.tex) | the source, and the labels of the other papers that this one cites |
| [`S6_series_IV.pdf`](v3/S6_series_IV.pdf) | the paper, with all its links |
| [`code/`](v3/code/), [`data.zip`](v3/data.zip), [`PROGRAMS.tsv`](v3/PROGRAMS.tsv) | the programs the paper names, its computed data, and the list of both with sizes and checksums |
| [`STATEMENTS.tsv`](v3/STATEMENTS.tsv), [`NUMBERS_FROM_v2.tsv`](v3/NUMBERS_FROM_v2.tsv) | every numbered statement with its permanent tag, and its number in version 2 |
| [`CHECK_EVENTS.tsv`](v3/CHECK_EVENTS.tsv) | the check events for the paper's statements |
| [`PROVENANCE.md`](v3/PROVENANCE.md), [`RELEASED.md`](v3/RELEASED.md), [`MANIFEST.sha256`](v3/MANIFEST.sha256) | who wrote and checked what; where it was released; checksums |

## Version 2 (14 December 2026)

The text of checkpoint 8 of the run S6_PROOF_AND_PROVENANCE_C2, published on [openmaths.org](https://openmaths.org/research/papers/s6-iv/) as version 2, the same PDF as here. 1949 pages, 413 numbered statements, 183 of them new. Its title page, abstract and PDF metadata title were changed on 15 December 2026: the title page and the metadata title carry only the title, and the abstract keeps its result sentences without those that only say whose theorems are used. Not deposited on Hexagon.

What changed since version 1, and who wrote and checked what: [`v2/PROVENANCE.md`](v2/PROVENANCE.md). No human has checked the mathematics.

### Main theorems

- **Theorem A** (tag `03KJ`, p. 8): The physical transfer and the reference return
- **Theorem B** (tag `03KK`, p. 9): Primitive generators, the source catalogue and the fixed-edge flop
- **Theorem C** (tag `03KL`, p. 10): Scalar returns on every ordered cusp fan
- **Theorem D** (tag `03KM`, p. 11): The marked source loops and their exact parameter degrees
- **Theorem E** (tag `03KN`, p. 12): The E6 order-three loops with sixteen fan values
- **Theorem F** (tag `03KO`, p. 13): The E6 selected-infinity loops and all odd residues
- **Theorem G** (tag `03KP`, p. 13): The selected-I3 loop realizes every class for every reduced cap
- **Theorem H** (tag `03K8`, p. 14): The Liu–Rollenske covering parameter

### Left open in the paper

- Open problem 32.1 (tag `02VN`, p. 1914): Remaining attachments

### Files of this version (`v2/`)

| File | What it is |
|---|---|
| [`S6_series_IV.tex`](v2/S6_series_IV.tex) | the source |
| [`xref_in.tex`](v2/xref_in.tex) | the labels of the other papers that this one cites, as web links |
| [`S6_series_IV.pdf`](v2/S6_series_IV.pdf) | the paper, with all its links |
| [`computations/C2_K107_replay/`](v2/computations/C2_K107_replay/) | the replay suite the paper names, with its README |
| [`moved_out/`](v2/moved_out/) | the two sections that left the paper, to which it points |
| [`STATEMENTS.tsv`](v2/STATEMENTS.tsv) | every numbered statement with its permanent tag |
| [`NUMBERS_FROM_v1.tsv`](v2/NUMBERS_FROM_v1.tsv) | each tag's statement number in the previous version and in this one |
| [`PROGRAMS.tsv`](v2/PROGRAMS.tsv) | the programs it names: path in this repository, SHA-256 and size |
| [`PROVENANCE.md`](v2/PROVENANCE.md) | who wrote and checked what, and what changed |
| [`PUBLISHED.md`](v2/PUBLISHED.md) | where it was published |
| [`MANIFEST.sha256`](v2/MANIFEST.sha256) | checksums |

The sections below describe version 1; its folder `v1/` also holds that version's check records, sources and programs.

## Main theorems

- **Theorem A** (tag `03KJ`, p. 6): The physical transfer and the reference return
- **Theorem B** (tag `03KK`, p. 7): Primitive generators, the source catalogue and the fixed-edge flop
- **Theorem C** (tag `03KL`, p. 7): Scalar returns on every ordered cusp fan
- **Theorem D** (tag `03KM`, p. 8): The marked source loops and their exact parameter degrees
- **Theorem E** (tag `03KN`, p. 9): The E6 order-three loops with sixteen fan values
- **Theorem F** (tag `03KO`, p. 10): The E6 selected-infinity loops and all odd residues
- **Theorem G** (tag `03KP`, p. 10): The selected-I3 loop realizes every class for every reduced cap

## Left open in the paper

- Open problem 24.1 (tag `02VN`, p. 1801): Remaining attachments
- Open problem 25.1 (tag `03LJ`, p. 1805): Original selected-I3 auxiliary-array reconstruction

## Checks recorded for its statements

- proof steps examined: 772
- independent re-derivations: 11
- computations or certificates: 368
- readings of proofs and applications: 1,206
- uses as background: 61
- refutations of earlier forms, corrected: 67

No human has checked the mathematics. The models, their settings and the dates are in `CHECK_EVENTS.tsv`.

## Files of this version (`v1/`)

| File | What it is |
|---|---|
| [`S6_series_IV.tex`](v1/S6_series_IV.tex) | the deposited source, main file |
| [`S6_series_IV_contents.tex`](v1/S6_series_IV_contents.tex) | the deposited source, the table of contents it reads |
| [`S6_series_IV_labels.tex`](v1/S6_series_IV_labels.tex) | the deposited source, the labels it reads |
| [`S6_series_IV_part1.tex`](v1/S6_series_IV_part1.tex) | the deposited source, part |
| [`S6_series_IV_part2.tex`](v1/S6_series_IV_part2.tex) | the deposited source, part |
| [`S6_series_IV_part3.tex`](v1/S6_series_IV_part3.tex) | the deposited source, part |
| [`S6_series_IV.pdf`](v1/S6_series_IV.pdf) | the paper |
| [`STATEMENTS.tsv`](v1/STATEMENTS.tsv) | every statement with its permanent tag |
| [`CHECK_EVENTS.tsv`](v1/CHECK_EVENTS.tsv) | every check |
| [`SOURCES.tsv`](v1/SOURCES.tsv) | the bibliography |
| [`PROGRAMS.tsv`](v1/PROGRAMS.tsv) | the programs and outputs it names |
| [`PROVENANCE.md`](v1/PROVENANCE.md) | who found, wrote and checked what |
| [`MANIFEST.sha256`](v1/MANIFEST.sha256) | checksums |

