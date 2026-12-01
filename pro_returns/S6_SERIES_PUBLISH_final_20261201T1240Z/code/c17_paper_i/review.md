# Paper I, continuation 17: source and proof review

Date: 30 November 2026. Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; inherited effort setting not separately exposed. The source began from the attached published `S6_series_I_public_v1.tex`, SHA-256 `e9674156fcfb86ef391040a7fb9e6db91fdcd11b9139eee788ee0e53325e5612`. The old defect history is retained. Every source mutation in this continuation has an exact old/new row appended to `S6_SERIES_PUBLISH_defects_I.tsv`.

## Six findings and the actual mathematical checks

**V4-I-01Q6-CITATION, tag 01Q6, `fam:src:A.5.1`.** Read the classification and its proof, and the complete canonical-ring/pencil supplier `fam:src:A.1.1`. The degree-two anticanonical evaluation pencil is functorial under biholomorphism; it gives a projective base map. The reduced nonnormal cusp and the finite fibres of multiplicities three and four are intrinsically distinguished and fix the three base values. In an affine coordinate, fixing zero and infinity forces a diagonal Möbius matrix, and fixing one makes its two diagonal entries equal. The proof now names the exact supplier rather than referring to an unspecified reconstruction. No classification statement was broadened.

**V4-I-03LI-DETAIL, tag 03LI, `inv:C3.8:operator-comparison`.** Read the old and new proofs and suppliers `inv:A3.2`, `inv:C1.1`, `inv:C1.2`, `inv:C3.1`, `inv:C3.2`, and `inv:C3.7`. Pullback commutes with partial, bar-partial and conjugation, and therefore descends through the Aeppli quotient. The proved conjugate basis has real fixed vectors `z[Q]+conj(z)[conj Q]`, with restriction `2Re(z) eta`; source and target real dimensions are two and four. The harmonic expression is the normalized Riesz vector for the restriction coefficient. The denominator is positive because some class restricts to eta; its coefficient is one. The restriction image is complex one-dimensional; the Leray kernel is one-dimensional and contains the nonzero class `d_1 g`, whose fibre restriction is zero. Thus both lifts differ by `C d_1 g`. The addition supplies the missing proof and removes duplicated proof prose from the statement.

**V4-I-0305-SCOPE, tag 0305, `push:src:B.3.1`.** Read all four proof steps, the finite quotient model and the plain cusp model. The obstruction uses the component local system on the full ordinary base, constructed from the prescribed twelve-cycle plumbing charts. Finite peripheral rotations, after all permitted relabellings, have sums 7, 1, 11 or 5 modulo twelve; the prescribed plain cusp has identity transport. The precise ordinary-chart hypothesis is now in the statement. This argument makes no assertion about unspecified ordinary central models.

**V4-I-0318-TENSOR-SCOPE, tag 0318, `push:src:B.4.8`.** Read the complete good-reduction interface proof. The nonzero mixed Chern covector is `(0,mN)`. Both swept tori bound in the stated semistable interface; rational tails contract to the good-reduction model. A fibre translation changes the swept torus by fibre classes, and the line has fibre degree zero. An extending tensor factor has zero evaluation on both bounding tori only when its extension and punctured comparison are on the same candidate interface. The statement now retains that exact datum. The evaluation isomorphism of a line with its inverse remains explicit in the following remark; it does not erase the individual extension obstruction.

**V4-I-030M-LOOP-SIGN, tag 030M, `push:src:B.4.18`.** Read all ten old/new proof steps and the common convention. The positive fractional deck is `D_+(s,j)=(s+1,j+1)` and its inverse is the clockwise endpoint map. A positive based path lifts from `(s,j)` to `(s+1,j)`; the endpoint identification returns it to `(s,j-1)`. Component zero therefore goes to eleven, refuting the old positive-loop `+1` clause. The corrected sentence is `-1`. The fractional deck, affine gauge, twelfth power, free finite quotient and two-open gluing keep their proved formulas. Fresh subtraction verifies both differences of F, the twelve-fold sum, the r-loop defect, phase cancellation, commuting shears and freeness on every singleton/adjacent pair. These are computations after exposure to the target, not blind independent proofs.

**V4-I-030P-NODAL-NORMAL, tag 030P, `push:src:B.4.20`.** Read all ten proof steps and the Kato-family construction. The Cartier functions `h=pi*w-s` glue with factor a(s), whose pullback to every rational normalization component is trivial. For n at least two, the two node incidences add two to component square minus two. For n equal to one, normalization `nu:P1 -> C` has two node preimages p,q, and the local two-branch Cartier equation gives `nu*O(C)=N_nu tensor O(p+q)`. Thus the Cartier pullback has degree zero and the immersed-normal line has degree minus two. This exact morphism and the two branch contributions replace the former ambiguous phrase.

## Additional whole-source D26/D27 pass

Read the complete statements of all 333 numbered units, including the front main theorems, later arithmetic propositions and appendices. The two unnumbered final open-arithmetic sections were also read for their exact claimed/open scope. Read the actual contexts and proof maps selected by the register criterion; the search list `D27_locations.txt` is an index, not a completion test. `pass_progress.tsv` records the bounded source pass. The common register currently contains 27 types, so there is no D28-or-later criterion to apply.

Four additional D26 repairs are logged:

1. `ari:C.4.3` now states integer m at least two for the local-height formula with m congruent to plus/minus one modulo n. The excluded m=1 expression has denominator zero. On the repaired domain the congruence makes mP nonzero and the denominator positive. The main theorem already states m at least two; the order-four-through-eight computations use m=n-1 at least three, and the resultant construction uses m=n+1.
2. `ari:C.8.4` now states the smooth base and `2^k P_t != O` for the general quotient E_k. The separate removable value at t=1 is retained. In the maximum proof, the n=2 region has no two-torsion section point, and the n=4,8 regions have the displayed positive polynomial lower bounds; thus its uses remain within the repaired domain.
3. `push:src:B.4.22` now binds n to the positive integers. The n=1 base charts, the A_(n-1) resolution, and the triangle subdivision prove that complete range. At n=0, q=s^n is constant and cannot have the asserted divisor role. The endpoint triangulation gives one chart at n=1; the universal triangle determinants and n-squared count were recomputed.
4. `ari:C.7.12` now binds q in v=u/q to the positive integers. The full proof chooses a positive common denominator and proves its irrational multiplier and positive quadratic-growth argument for every such q, including q=1. The nontorsion division logarithm keeps g(v) nonzero.

D27 found no incompatible smooth target in the read current source. In particular:

- The real fixed-set recognition `mapsI:src:A.3.3` was read with the complete fixed-fibre table and reflected lattice maps. The negative-imaginary case is the boundary of D2 times D2 after the orbit surface is proved a disc. In the positive-imaginary case the two cap meridians and their return matrix have determinant of absolute value one. Their explicit solid-torus gluing gives S3 and Euler class of absolute value one. Fresh integer multiplication verifies the conjugacies, `C(u+w)=-w+d`, and return `w -> -w, d -> d`.
- The filled target `mapsI:src:A.1.3` has primitive meridians of determinant p. Its exact Bezout change of basis gives `3q0-ap=4`; the absolute-p-one case has an integral meridian basis. The weighted circle action identifies the original knot exterior with its peripheral structure.
- `fam:src:A.4.2` uses the real map `Pi(c) Pi(c*)^{-1}`, identifies every marked lattice vector, and has positive determinant in the admissible domain. This is the exact map for the asserted torus diffeomorphism.
- The scalar Hopf identification in `push:src:B.4.7` is radial quotient plus phase untwisting. The conductor inclusion matrix is unimodular, so the claimed central integral homology is obtained through the actual inclusion maps.
- The smooth monodromy comparison in `push:src:E.1.3` comes from holomorphic family comparisons and paths in the connected automorphism group; it preserves the parameter-circle orientation.

The 333 scope-reading events are explicitly background/scope events. They are not represented as full independent reproofs. The proof comparisons and actual computations have separate events in `code/c17_paper_i/CHECK_EVENTS.tsv`.

## Receiving uses in the five papers

The complete body search for each repaired label and alias is saved in `receiving_uses.tsv` and `D26_receiving_uses.tsv`. This was followed by reading the current receiving statements and the proof contexts where the repaired detail is used. In Paper I these include the intrinsic classification/conjugation and Albanese arguments, the finite connector, component cover, cusp multiplicity bound, fixed-cocharacter constructions and insertions, the global partial-filling cocycle, log-torus torsor and noncompletion statements, the two later Kato/collar models, and the arithmetic maximum/resultant uses. They use the preserved construction and the corrected exact scope; none requires another source edit.

The only direct receiving body use outside Paper I among the six finding labels is Paper II's marked-conventions definition, which uses the standard fixed family classification and separately cites arbitrary-data normalization. That statement remains valid. No direct body use of the four additional scope-repair labels was found in Papers II--V. No cross-paper source mutation is required by these changes. This is a label/alias and actual receiving-context claim; it is not a theorem asserting absence of every conceptual dependency.

## Links, notation, common table and provenance

Removed the 78 per-program hyperlink wrappers from the Programs table, retaining every printed program name as plain text. The single records-page link and one repository commit are in Methodology. `S6_SERIES_PUBLISH_records_I.tsv` lists 79 programs, including the fresh repair recomputation. Full historical paths are validated against the attached repository path list; historical hashes are attributed to the attached byte-verification receipt, not described as newly downloaded current bytes. The current run's new program hash is computed from its actual file.

Cited result 23.10 now consistently distinguishes the arithmetic X,Y coordinates from the smooth root-model x,y coordinates. Both substitutions and points are freshly recomputed. The common table's Paper II Uses entry is I, III, IV, as verified by its owner from II.5.12's integral H2 comparison with III.3.10. Current model, mode, dates and effort availability are recorded in Methodology. The printed check totals still await the root's merged-event recount; their existing numbers have not been fabricated or manually incremented here.

## Builds and page gate

Current source: `f395250d9b2dbd4af1dc6e19d54a1130746202a006ba53d53ead9f108fd8ed8b`.

Both three-pass builds succeeded, with zero errors, unresolved references/citations or overfull boxes:

- Current kernel 2026-11-01, `c17_i_scope_current`: 346 pages; PDF SHA-256 `d220ad814bbe85796a345ae784b933e1dc6b22962698f0a9f8443eb92a91df47`.
- Legacy kernel 2024-11-01, `c17_i_scope_legacy`: 346 pages; PDF SHA-256 `e649bf3580f91fd728ea53fea8a5d06d8776ec1068160a7dc17f2d6c37f0b906`.

All edit batches were followed by builds. The one intermediate 74.01965pt overfull line in the repository hash was repaired by giving the hash its own line. The final source has zero overfull boxes. The two earlier builds of the unmodified published source also passed under both kernels at346 pages.

Whole-image comparison against the attached previous actual page readings gives311 exact matches and35 changed pages at this stage. The whole rendered PNG includes the page number. It does not award a new reading to a changed page. Changed pages are6,16,17,30,40,51--59,74,103--105,175,183,201--203,222,224,228,233,263,264,294,310,314,330--332. Per root direction, the large pagination-dependent sweep is deferred until the shared references and merged check totals settle. The source/proof closures and PDF build status are therefore separate from final image completion.


## Bounded current image gate and canonical PDF

The clean current-kernel 346-page PDF was promoted to the canonical Paper I PDF (SHA-256 `d220ad814bbe85796a345ae784b933e1dc6b22962698f0a9f8443eb92a91df47`). Sixteen actual current page images were read: 30, 40, 51, 104, 105, 183, 201, 202, 203, 222, 224, 228, 233, 263, 264, 310. Their page-specific observations are appended to the canonical reading log and recorded in `core_image_reading.json`. No layout defect was found on these images. All 103 continuation edits now have exact old/new source spans mapped to the adjacent build pages in the defect file and `edit_page_maps.tsv`; these mappings describe the respective historical edit, including later superseding edits. The complete final image pass, introduction reread, shared reference refresh, and recomputed Methodology counts remain pending the root integration.

## Event-type correction (prompt section 4.3)

The exposed reviews in this run have been reclassified as **used and rechecked in this run**. Computational events use **computation or formal certificate**. Event ids, actual outcomes and reading scopes are preserved. The direct type changes are in `event_type_corrections.tsv`; no new independent or targeted-proof credit is claimed. Historical inputs were not changed.


## Recovery consolidation of historical evidence — 1 December 2026

Consolidated 2026-12-01T11:57:55.128635+00:00. This section preserves the scope of the recovered search/index and progress files. It creates no check event or new proof-reading claim. Historical line numbers are retained as stored; the capture files did not independently pin their source hash. The exact current literal captures were located uniquely in the sources identified below; current line/owner entries describe that source-location join only.

| Paper | Current source used for exact locator join |
| --- | --- |
| I | d47c9c0fa2be64e64d2d7f6380f9b54be6fac239c3edd97e55305257443bd116 |
| II | 0f46fa0162376cac197e2e08046c66e851e28806a23af9fa8b0e4d978b5bbcee |

### Four domain repairs: all 20 captured uses

The source/proof assessment and limitations are in the preceding “Receiving uses in the five papers” and D26/D27 sections. Header registrations, dependency metadata and navigation entries do not add independent applications or proof credit.

| Original row | Paper | Supplier label/tag | Historical capture line | Current exact-match line | Actual owning statement or navigation scope | Capture role |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | I | ari:C.4.3 | 5248 | 572 | series:I:A | StatementRecord dependency metadata |
| 2 | I | ari:C.8.4 | 5248 | 572 | series:I:A | StatementRecord dependency metadata |
| 3 | I | ari:C.4.3 | 5792 | 1116 | front/outline or Programs navigation outside a formal proof | front summary/outline |
| 4 | I | ari:C.8.4 | 5801 | 1125 | front/outline or Programs navigation outside a formal proof | front summary/outline |
| 5 | I | ari:C.4.3 | 6173 | 1498 | front/outline or Programs navigation outside a formal proof | front summary/outline |
| 6 | I | ari:C.4.3 | 7158 | 2483 | ari:C.4.3 | receiving body context |
| 7 | I | ari:C.4.3 | 7159 | 2484 | ari:C.4.3 | StatementRecord dependency metadata |
| 8 | I | ari:C.4.3 | 7223 | 2548 | ari:C.4.4 | StatementRecord dependency metadata |
| 9 | I | ari:C.4.3 | 7308 | 2633 | ari:C.4.4 | receiving body context |
| 10 | I | ari:C.8.4 | 7952 | 3277 | ari:C.8.4 | receiving body context |
| 11 | I | ari:C.8.4 | 7953 | 3278 | ari:C.8.4 | StatementRecord dependency metadata |
| 12 | I | ari:C.8.4 | 8019 | 3344 | fam:src:C.2.3 | StatementRecord dependency metadata |
| 13 | I | push:src:B.4.22 | 23978 | 19303 | push:src:B.4.22 | receiving body context |
| 14 | I | push:B422 | 23979 | 19304 | push:src:B.4.22 | label/tag or supplier-header registration |
| 15 | I | push:src:B.4.22 | 23980 | 19305 | push:src:B.4.22 | StatementRecord dependency metadata |
| 16 | I | ari:C.7.12 | 30554 | 25879 | ari:C.7.12 | receiving body context |
| 17 | I | ari:C.7.12 | 30555 | 25880 | ari:C.7.12 | StatementRecord dependency metadata |
| 18 | I | ari:C.4.3 | 32295 | 27620 | front/outline or Programs navigation outside a formal proof | label/tag or supplier-header registration |
| 19 | I | ari:C.8.4 | 32295 | 27620 | front/outline or Programs navigation outside a formal proof | label/tag or supplier-header registration |
| 20 | I | push:src:B.4.22 | 32377 | 27702 | front/outline or Programs navigation outside a formal proof | Programs navigation |

### Six findings: all 72 captured uses

The source/proof assessment and limitations are in the preceding “Receiving uses in the five papers” and D26/D27 sections. Header registrations, dependency metadata and navigation entries do not add independent applications or proof credit.

| Original row | Paper | Supplier label/tag | Historical capture line | Current exact-match line | Actual owning statement or navigation scope | Capture role |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | I | 01Q6 | 5338 | 662 | series:I:B | StatementRecord dependency metadata |
| 2 | I | 01Q6 | 5826 | 1150 | front/outline or Programs navigation outside a formal proof | front summary/outline |
| 3 | I | 01Q6 | 8827 | 4151 | fam:src:A.5.1 | receiving body context |
| 4 | I | 01Q6 | 8828 | 4152 | fam:src:A.5.1 | StatementRecord dependency metadata |
| 5 | I | 01Q6 | 8878 | 4202 | I:remark:rank-one-nodal-model | receiving body context |
| 6 | I | 01Q6 | 9002 | 4326 | fam:src:B.2.2 | StatementRecord dependency metadata |
| 7 | I | 01Q6 | 9004 | 4328 | fam:src:B.2.2 | receiving body context |
| 8 | I | 01Q6 | 9014 | 4338 | fam:src:B.2.2 | receiving body context |
| 9 | I | 01Q6 | 14313 | 9629 | fam:src:B.4.2 | StatementRecord dependency metadata |
| 10 | I | 01Q6 | 14376 | 9692 | fam:src:B.4.2 | receiving body context |
| 11 | I | 01Q6 | 15100 | 10416 | ari:C.2.1 | StatementRecord dependency metadata |
| 12 | I | 01Q6 | 15139 | 10455 | ari:C.2.1 | receiving body context |
| 13 | I | 01Q6 | 19194 | 14510 | push:src:B.1.2 | StatementRecord dependency metadata |
| 14 | I | 01Q6 | 19300 | 14616 | push:src:B.1.2 | receiving body context |
| 15 | I | 01Q6 | 20445 | 15761 | I:finite-connector-two-logarithms | StatementRecord dependency metadata |
| 16 | I | 03LI | 13227 | 8551 | inv:C3.8:operator-comparison | label/tag or supplier-header registration |
| 17 | I | 03LI | 13228 | 8552 | inv:C3.8:operator-comparison | StatementRecord dependency metadata |
| 18 | I | 0305 | 19469 | 14785 | push:src:B.3.1 | receiving body context |
| 19 | I | 0305 | 19470 | 14786 | push:src:B.3.1 | StatementRecord dependency metadata |
| 20 | I | 0305 | 19545 | 14861 | push:src:B.3.2 | StatementRecord dependency metadata |
| 21 | I | 0305 | 19548 | 14864 | push:src:B.3.2 | receiving body context |
| 22 | I | 0305 | 19590 | 14906 | push:src:B.3.3 | StatementRecord dependency metadata |
| 23 | I | 0305 | 20445 | 15761 | I:finite-connector-two-logarithms | StatementRecord dependency metadata |
| 24 | I | 0305 | 20456 | 15772 | I:finite-connector-two-logarithms | receiving body context |
| 25 | I | 0305 | 21349 | 16665 | push:src:B.4.9 | StatementRecord dependency metadata |
| 26 | I | 0305 | 21373 | 16689 | push:src:B.4.9 | receiving body context |
| 27 | I | 0305 | 21447 | 16763 | push:src:B.4.9 | receiving body context |
| 28 | I | 0305 | 22546 | 17862 | push:src:B.4.15 | StatementRecord dependency metadata |
| 29 | I | 0305 | 22574 | 17890 | push:src:B.4.15 | receiving body context |
| 30 | I | 0305 | 22811 | 18127 | push:src:B.4.16 | StatementRecord dependency metadata |
| 31 | I | 0305 | 22828 | 18144 | push:src:B.4.16 | receiving body context |
| 32 | I | 0305 | 22885 | 18201 | push:src:B.4.16 | receiving body context |
| 33 | I | 0305 | 23030 | 18346 | push:src:B.4.18 | StatementRecord dependency metadata |
| 34 | I | 0305 | 23042 | 18358 | push:src:B.4.18 | receiving body context |
| 35 | I | 0305 | 32392 | 27708 | front/outline or Programs navigation outside a formal proof | Programs navigation |
| 36 | I | 0318 | 21171 | 16487 | push:src:B.4.8 | receiving body context |
| 37 | I | 0318 | 21172 | 16488 | push:src:B.4.8 | StatementRecord dependency metadata |
| 38 | I | 0318 | 21344 | 16660 | I:individual-normal-winding | StatementRecord dependency metadata |
| 39 | I | 0318 | 21345 | 16661 | I:individual-normal-winding | receiving body context |
| 40 | I | 0318 | 21541 | 16857 | push:src:B.4.10 | StatementRecord dependency metadata |
| 41 | I | 0318 | 21574 | 16890 | push:src:B.4.10 | receiving body context |
| 42 | I | 0318 | 21762 | 17078 | push:src:B.4.10 | receiving body context |
| 43 | I | 0318 | 21766 | 17082 | push:src:B.4.10 | receiving body context |
| 44 | I | 0318 | 22238 | 17554 | push:src:B.4.13 | StatementRecord dependency metadata |
| 45 | I | 0318 | 22335 | 17651 | push:src:B.4.13 | receiving body context |
| 46 | I | 030P | 23494 | 18810 | push:src:B.4.20 | receiving body context |
| 47 | I | 030P | 23495 | 18811 | push:src:B.4.20 | label/tag or supplier-header registration |
| 48 | I | 030P | 23496 | 18812 | push:src:B.4.20 | StatementRecord dependency metadata |
| 49 | I | 030P | 23702 | 19018 | push:src:B.4.21 | StatementRecord dependency metadata |
| 50 | I | 030P | 23743 | 19059 | push:src:B.4.21 | receiving body context |
| 51 | I | 030P | 23989 | 19305 | push:src:B.4.22 | StatementRecord dependency metadata |
| 52 | I | 030P | 32382 | 27698 | front/outline or Programs navigation outside a formal proof | Programs navigation |
| 53 | I | 030M | 23028 | 18344 | push:src:B.4.18 | receiving body context |
| 54 | I | 030M | 23029 | 18345 | push:src:B.4.18 | label/tag or supplier-header registration |
| 55 | I | 030M | 23030 | 18346 | push:src:B.4.18 | StatementRecord dependency metadata |
| 56 | I | 030M | 23247 | 18563 | I:two-axial-model-comparison | StatementRecord dependency metadata |
| 57 | I | 030M | 23248 | 18564 | I:two-axial-model-comparison | receiving body context |
| 58 | I | 030M | 23255 | 18571 | push:src:B.4.19 | StatementRecord dependency metadata |
| 59 | I | 030M | 23268 | 18584 | push:src:B.4.19 | receiving body context |
| 60 | I | 030M | 23438 | 18754 | push:src:B.4.19 | receiving body context |
| 61 | I | 030M | 23441 | 18757 | push:src:B.4.19 | receiving body context |
| 62 | I | 030M | 23470 | 18786 | push:src:B.4.19 | receiving body context |
| 63 | I | 030M | 23479 | 18795 | push:src:B.4.19 | receiving body context |
| 64 | I | 030M | 24309 | 19625 | push:src:B.4.24 | StatementRecord dependency metadata |
| 65 | I | 030M | 24316 | 19632 | push:src:B.4.24 | receiving body context |
| 66 | I | 030M | 24330 | 19646 | push:src:B.4.24 | receiving body context |
| 67 | I | 030M | 24418 | 19734 | push:src:B.4.24 | receiving body context |
| 68 | I | 030M | 24432 | 19748 | push:src:B.4.24 | receiving body context |
| 69 | I | 030M | 24857 | 20173 | push:src:B.4.26 | receiving body context |
| 70 | I | 030M | 32378 | 27694 | front/outline or Programs navigation outside a formal proof | Programs navigation |
| 71 | II | 01Q6 | 6301 | 1827 | def:II:marked-conventions | StatementRecord dependency metadata |
| 72 | II | 01Q6 | 6376 | 1902 | def:II:marked-conventions | receiving body context |

### D27 discovery index and actual proof-reading boundary

The recovered 95-line discovery index contained twelve historical shared-reference macro definitions and 83 body occurrences. Every body capture occurs uniquely in the current Paper I source. The twelve old macro captures are absent as literal lines after the shared-reference refresh; they are retained below as historical navigation indices. These lexical hits are discovery scope only. The actual complete map/gluing readings remain the five bounded cases described above: `mapsI:src:A.3.3`, `mapsI:src:A.1.3`, `fam:src:A.4.2`, `push:src:B.4.7`, and `push:src:E.1.3`, with their canonical event outcomes and separate computations.

| Original row | Historical capture line | Current exact-match line | Owning statement or historical macro key | Evidence role |
| --- | --- | --- | --- | --- |
| 1 | 2301 |  | wb:cusp-cone-U12-homeomorphism | historical shared-reference macro; no body/proof credit |
| 2 | 2302 |  | wb:cusp-cone-U24-homeomorphism | historical shared-reference macro; no body/proof credit |
| 3 | 2352 |  | wb:sphere-metric-C-boundary-quotient-homeomorphism | historical shared-reference macro; no body/proof credit |
| 4 | 4702 |  | mapsI:top:prop:topological-spine | historical shared-reference macro; no body/proof credit |
| 5 | 4807 |  | courseIII:spin6:1 | historical shared-reference macro; no body/proof credit |
| 6 | 4808 |  | courseIII:spin6:2 | historical shared-reference macro; no body/proof credit |
| 7 | 4809 |  | courseIII:spin6:3 | historical shared-reference macro; no body/proof credit |
| 8 | 4810 |  | courseIII:spin6:4 | historical shared-reference macro; no body/proof credit |
| 9 | 4811 |  | courseIII:spin6:5 | historical shared-reference macro; no body/proof credit |
| 10 | 4812 |  | courseIII:spin6:6 | historical shared-reference macro; no body/proof credit |
| 11 | 4813 |  | courseIII:spin6:7.1 | historical shared-reference macro; no body/proof credit |
| 12 | 4814 |  | courseIII:spin6:7.2 | historical shared-reference macro; no body/proof credit |
| 13 | 5387 | 711 | series:I:B | body discovery occurrence; actual reviewed scope limited as above |
| 14 | 6051 | 1375 | front/outline or Programs navigation outside a formal proof | body discovery occurrence; actual reviewed scope limited as above |
| 15 | 6078 | 1402 | front/outline or Programs navigation outside a formal proof | body discovery occurrence; actual reviewed scope limited as above |
| 16 | 6197 | 1522 | def:common-conventions | body discovery occurrence; actual reviewed scope limited as above |
| 17 | 9359 | 4684 | push:src:E.1.3 | body discovery occurrence; actual reviewed scope limited as above |
| 18 | 10050 | 5375 | fam:src:D.1.2 | body discovery occurrence; actual reviewed scope limited as above |
| 19 | 10431 | 5756 | fam:src:D.2.1 | body discovery occurrence; actual reviewed scope limited as above |
| 20 | 10633 | 5958 | fam:src:C.3.2 | body discovery occurrence; actual reviewed scope limited as above |
| 21 | 10887 | 6212 | push:src:E.3.1 | body discovery occurrence; actual reviewed scope limited as above |
| 22 | 11044 | 6369 | inv:D1.2 | body discovery occurrence; actual reviewed scope limited as above |
| 23 | 11084 | 6409 | inv:A1.0 | body discovery occurrence; actual reviewed scope limited as above |
| 24 | 11089 | 6414 | inv:A1.0 | body discovery occurrence; actual reviewed scope limited as above |
| 25 | 11255 | 6580 | inv:A1.2 | body discovery occurrence; actual reviewed scope limited as above |
| 26 | 11550 | 6875 | pub:I:residue-kernel-rank | body discovery occurrence; actual reviewed scope limited as above |
| 27 | 11565 | 6890 | pub:I:residue-kernel-rank | body discovery occurrence; actual reviewed scope limited as above |
| 28 | 11665 | 6990 | inv:A2.4 | body discovery occurrence; actual reviewed scope limited as above |
| 29 | 12278 | 7603 | inv:C3.2 | body discovery occurrence; actual reviewed scope limited as above |
| 30 | 14306 | 9631 | fam:src:B.4.2 | body discovery occurrence; actual reviewed scope limited as above |
| 31 | 14311 | 9636 | fam:src:B.4.2 | body discovery occurrence; actual reviewed scope limited as above |
| 32 | 14649 | 9974 | mapsI:src:A.3.3 | body discovery occurrence; actual reviewed scope limited as above |
| 33 | 14650 | 9975 | mapsI:src:A.3.3 | body discovery occurrence; actual reviewed scope limited as above |
| 34 | 14703 | 10028 | mapsI:src:A.3.3 | body discovery occurrence; actual reviewed scope limited as above |
| 35 | 14784 | 10109 | push:src:C.3.5 | body discovery occurrence; actual reviewed scope limited as above |
| 36 | 14915 | 10240 | push:src:C.3.5 | body discovery occurrence; actual reviewed scope limited as above |
| 37 | 15948 | 11273 | push:src:D.2.3 | body discovery occurrence; actual reviewed scope limited as above |
| 38 | 15998 | 11323 | push:src:D.2.4 | body discovery occurrence; actual reviewed scope limited as above |
| 39 | 16154 | 11479 | push:src:D.3.1 | body discovery occurrence; actual reviewed scope limited as above |
| 40 | 17298 | 12623 | fam:src:E.2.1 | body discovery occurrence; actual reviewed scope limited as above |
| 41 | 17992 | 13317 | push:src:A.3.1 | body discovery occurrence; actual reviewed scope limited as above |
| 42 | 17998 | 13323 | push:src:A.3.1 | body discovery occurrence; actual reviewed scope limited as above |
| 43 | 18068 | 13393 | push:src:A.3.1 | body discovery occurrence; actual reviewed scope limited as above |
| 44 | 18134 | 13459 | night:P2.11 | body discovery occurrence; actual reviewed scope limited as above |
| 45 | 18140 | 13465 | night:P2.11 | body discovery occurrence; actual reviewed scope limited as above |
| 46 | 18142 | 13467 | night:P2.11 | body discovery occurrence; actual reviewed scope limited as above |
| 47 | 18152 | 13477 | I:Euler-zero-pinching-smoothing | body discovery occurrence; actual reviewed scope limited as above |
| 48 | 18162 | 13487 | I:Euler-zero-pinching-smoothing | body discovery occurrence; actual reviewed scope limited as above |
| 49 | 18163 | 13488 | I:Euler-zero-pinching-smoothing | body discovery occurrence; actual reviewed scope limited as above |
| 50 | 18288 | 13613 | push:src:A.4.1 | body discovery occurrence; actual reviewed scope limited as above |
| 51 | 18297 | 13622 | push:src:A.4.2 | body discovery occurrence; actual reviewed scope limited as above |
| 52 | 18410 | 13735 | push:src:A.4.3 | body discovery occurrence; actual reviewed scope limited as above |
| 53 | 18420 | 13745 | push:src:A.4.3 | body discovery occurrence; actual reviewed scope limited as above |
| 54 | 18423 | 13748 | push:src:A.4.3 | body discovery occurrence; actual reviewed scope limited as above |
| 55 | 18425 | 13750 | push:src:A.4.3 | body discovery occurrence; actual reviewed scope limited as above |
| 56 | 18427 | 13752 | push:src:A.4.3 | body discovery occurrence; actual reviewed scope limited as above |
| 57 | 18435 | 13760 | push:src:A.4.3 | body discovery occurrence; actual reviewed scope limited as above |
| 58 | 18440 | 13765 | push:src:A.4.3 | body discovery occurrence; actual reviewed scope limited as above |
| 59 | 18554 | 13879 | push:src:A.4.6 | body discovery occurrence; actual reviewed scope limited as above |
| 60 | 18558 | 13883 | push:src:A.4.6 | body discovery occurrence; actual reviewed scope limited as above |
| 61 | 18567 | 13892 | push:src:A.4.7 | body discovery occurrence; actual reviewed scope limited as above |
| 62 | 18587 | 13912 | push:src:A.4.7 | body discovery occurrence; actual reviewed scope limited as above |
| 63 | 18630 | 13955 | push:src:A.4.7 | body discovery occurrence; actual reviewed scope limited as above |
| 64 | 18633 | 13958 | push:src:A.4.7 | body discovery occurrence; actual reviewed scope limited as above |
| 65 | 18715 | 14040 | push:src:A.4.8 | body discovery occurrence; actual reviewed scope limited as above |
| 66 | 18772 | 14097 | push:src:A.4.8 | body discovery occurrence; actual reviewed scope limited as above |
| 67 | 18870 | 14195 | push:src:A.4.8 | body discovery occurrence; actual reviewed scope limited as above |
| 68 | 18921 | 14246 | push:src:A.4.8 | body discovery occurrence; actual reviewed scope limited as above |
| 69 | 18923 | 14248 | push:src:A.4.8 | body discovery occurrence; actual reviewed scope limited as above |
| 70 | 19078 | 14403 | push:src:A.4.9 | body discovery occurrence; actual reviewed scope limited as above |
| 71 | 19087 | 14412 | push:src:A.4.5 | body discovery occurrence; actual reviewed scope limited as above |
| 72 | 19089 | 14414 | push:src:A.4.5 | body discovery occurrence; actual reviewed scope limited as above |
| 73 | 20181 | 15506 | push:src:B.3.7 | body discovery occurrence; actual reviewed scope limited as above |
| 74 | 20182 | 15507 | push:src:B.3.7 | body discovery occurrence; actual reviewed scope limited as above |
| 75 | 20331 | 15656 | push:src:B.3.7 | body discovery occurrence; actual reviewed scope limited as above |
| 76 | 20335 | 15660 | push:src:B.3.7 | body discovery occurrence; actual reviewed scope limited as above |
| 77 | 20336 | 15661 | push:src:B.3.7 | body discovery occurrence; actual reviewed scope limited as above |
| 78 | 20568 | 15893 | push:src:B.4.3 | body discovery occurrence; actual reviewed scope limited as above |
| 79 | 20570 | 15895 | push:src:B.4.3 | body discovery occurrence; actual reviewed scope limited as above |
| 80 | 20920 | 16245 | push:src:B.4.7 | body discovery occurrence; actual reviewed scope limited as above |
| 81 | 21022 | 16347 | push:src:B.4.7 | body discovery occurrence; actual reviewed scope limited as above |
| 82 | 21101 | 16426 | push:src:B.4.7 | body discovery occurrence; actual reviewed scope limited as above |
| 83 | 22207 | 17532 | push:src:B.4.12 | body discovery occurrence; actual reviewed scope limited as above |
| 84 | 22208 | 17533 | push:src:B.4.12 | body discovery occurrence; actual reviewed scope limited as above |
| 85 | 22210 | 17535 | push:src:B.4.12 | body discovery occurrence; actual reviewed scope limited as above |
| 86 | 22211 | 17536 | push:src:B.4.12 | body discovery occurrence; actual reviewed scope limited as above |
| 87 | 22212 | 17537 | push:src:B.4.12 | body discovery occurrence; actual reviewed scope limited as above |
| 88 | 22816 | 18141 | push:src:B.4.16 | body discovery occurrence; actual reviewed scope limited as above |
| 89 | 22904 | 18229 | push:src:B.4.16 | body discovery occurrence; actual reviewed scope limited as above |
| 90 | 22913 | 18238 | push:src:B.4.16 | body discovery occurrence; actual reviewed scope limited as above |
| 91 | 22993 | 18318 | push:src:B.4.17 | body discovery occurrence; actual reviewed scope limited as above |
| 92 | 26626 | 21951 | inv:B3.3 | body discovery occurrence; actual reviewed scope limited as above |
| 93 | 31272 | 26597 | fam:src:A.4.2 | body discovery occurrence; actual reviewed scope limited as above |
| 94 | 31564 | 26889 | push:src:E.2.1 | body discovery occurrence; actual reviewed scope limited as above |
| 95 | 31736 | 27061 | push:src:E.2.1 | body discovery occurrence; actual reviewed scope limited as above |

### Complete historical 333-unit source-scope index

Every row had the original status “D26/D27 source pass complete; page gate separate”, with D26 and D27 both “DONE”. Every row maps to exactly one existing canonical event of type “carried as background without fault found”. The original historical line bounds below are not current source locators. The two unnumbered final open-arithmetic sections remain covered by the separate prose scope statement above. The final current page/build gate is in `S6_SERIES_PUBLISH_reading_I.md`.

| Statement ID | Tag | Kind | Historical first line | Historical last line | Canonical scope event |
| --- | --- | --- | --- | --- | --- |
| series:I:A | 03JT | maintheorem | 5246 | 5336 | c17:I:0030 |
| series:I:B | 03JU | maintheorem | 5336 | 5410 | c17:I:0031 |
| series:I:C | 03JV | maintheorem | 5410 | 5497 | c17:I:0032 |
| series:I:D | 03JW | maintheorem | 5497 | 5571 | c17:I:0033 |
| series:I:E | 03JX | maintheorem | 5571 | 5645 | c17:I:0034 |
| series:I:F | 03JY | maintheorem | 5645 | 5703 | c17:I:0035 |
| series:I:G | 03JZ | maintheorem | 5703 | 6183 | c17:I:0036 |
| def:common-conventions | 01O1 | definition | 6183 | 6224 | c17:I:0037 |
| I:def:family-parameter | PI01 | definition | 6224 | 6248 | c17:I:0038 |
| inv:B1.0 | 01S2 | proposition | 6248 | 6288 | c17:I:0039 |
| I:def:root-bundles | PI02 | definition | 6288 | 6305 | c17:I:0040 |
| inv:D1.1 | 01SM | proposition | 6305 | 6382 | c17:I:0041 |
| I:def:theta-height | PI03 | definition | 6382 | 6418 | c17:I:0042 |
| I:period-determinant | PI04 | lemma | 6418 | 6453 | c17:I:0043 |
| I:def:Picard-coordinate | PI05 | definition | 6453 | 6464 | c17:I:0044 |
| I:special-coordinate-values | PI06 | remark | 6464 | 6489 | c17:I:0045 |
| I:weierstrass-comparison | 0002 | lemma | 6489 | 6544 | c17:I:0046 |
| fam:src:B.1.1 | 01Q7 | proposition | 6544 | 6629 | c17:I:0047 |
| fam:src:B.1.2 | 01Q8 | proposition | 6629 | 6648 | c17:I:0048 |
| fam:src:B.1.4 | 01QA | proposition | 6648 | 6675 | c17:I:0049 |
| I:theta-series-cusp-branch | IA21 | definition | 6675 | 6692 | c17:I:0050 |
| fam:src:C.1.1 | 01QH | proposition | 6692 | 6793 | c17:I:0051 |
| fam:src:C.2.1 | 01QJ | proposition | 6793 | 6832 | c17:I:0052 |
| I:logarithmic-lattice-norm | IA22 | definition | 6832 | 6877 | c17:I:0053 |
| ari:C.1.1 | 000I | proposition | 6877 | 6936 | c17:I:0054 |
| ari:C.1.2 | 000J | proposition | 6936 | 6996 | c17:I:0055 |
| fam:src:C.1.2 | 01QI | corollary | 6996 | 7022 | c17:I:0056 |
| I:division-model-convention | IA23 | remark | 7022 | 7038 | c17:I:0057 |
| ari:C.4.1 | 000P | cited | 7038 | 7091 | c17:I:0058 |
| ari:C.4.2 | 000Q | proposition | 7091 | 7157 | c17:I:0059 |
| ari:C.4.3 | 000R | proposition | 7157 | 7221 | c17:I:0060 |
| ari:C.4.4 | 000S | proposition | 7221 | 7312 | c17:I:0061 |
| ari:C.4.5 | 000T | corollary | 7312 | 7328 | c17:I:0062 |
| I:local-expansion-conventions | IA03 | definition | 7328 | 7361 | c17:I:0063 |
| ari:C.8.11 | 001L | proposition | 7361 | 7428 | c17:I:0064 |
| ari:C.3.1 | 000N | proposition | 7428 | 7519 | c17:I:0065 |
| ari:C.3.2 | 000O | proposition | 7519 | 7610 | c17:I:0066 |
| I:modular-arithmetic-discriminants | IA24 | remark | 7610 | 7635 | c17:I:0067 |
| ari:C.8.1 | 001J | proposition | 7635 | 7740 | c17:I:0068 |
| ari:C.8.2 | 001Q | proposition | 7740 | 7914 | c17:I:0069 |
| ari:C.8.3 | 001R | proposition | 7914 | 7951 | c17:I:0070 |
| ari:C.8.4 | 001S | proposition | 7951 | 8014 | c17:I:0071 |
| fam:src:C.2.3 | 01QL | theorem | 8014 | 8117 | c17:I:0072 |
| I:def:affine-covariance | PI08 | definition | 8117 | 8142 | c17:I:0073 |
| fam:src:A.1.1 | 01PZ | proposition | 8142 | 8252 | c17:I:0074 |
| I:canonical-Picard-classes | PI09 | remark | 8252 | 8270 | c17:I:0075 |
| fam:src:A.1.2 | 01Q0 | proposition | 8270 | 8321 | c17:I:0076 |
| fam:src:A.3.1 | 01Q2 | proposition | 8321 | 8768 | c17:I:0077 |
| fam:src:A.4.1 | 01Q3 | proposition | 8768 | 8812 | c17:I:0078 |
| fam:src:A.4.3 | 01Q5 | remark | 8812 | 8824 | c17:I:0079 |
| fam:src:A.5.1 | 01Q6 | theorem | 8824 | 8872 | c17:I:0080 |
| I:remark:rank-one-nodal-model | IP09 | remark | 8872 | 8921 | c17:I:0081 |
| fam:src:B.2.1 | 01QB | proposition | 8921 | 8998 | c17:I:0082 |
| fam:src:B.2.2 | 01QC | proposition | 8998 | 9026 | c17:I:0083 |
| fam:src:B.2.3 | 01QD | proposition | 9026 | 9052 | c17:I:0084 |
| fam:src:B.3.1 | 01QE | proposition | 9052 | 9194 | c17:I:0085 |
| I:def:higher-multiplicity-coordinates | IP10 | definition | 9194 | 9203 | c17:I:0086 |
| push:src:E.1.1 | 032R | proposition | 9203 | 9261 | c17:I:0087 |
| I:def:residual-cusp-defect | IP11 | definition | 9261 | 9276 | c17:I:0088 |
| push:src:E.1.2 | 032S | theorem | 9276 | 9322 | c17:I:0089 |
| push:src:E.1.3 | 032T | corollary | 9322 | 9367 | c17:I:0090 |
| I:def:period-domain | IP01 | definition | 9367 | 9395 | c17:I:0091 |
| fam:src:F.1.1 | 01R9 | theorem | 9395 | 9518 | c17:I:0092 |
| fam:src:F.1.2 | 01RA | proposition | 9518 | 9578 | c17:I:0093 |
| I:def:period-sign-domains | IP02 | definition | 9578 | 9590 | c17:I:0094 |
| fam:src:F.2.1 | 01RB | proposition | 9590 | 9626 | c17:I:0095 |
| fam:src:F.2.2 | 01RC | theorem | 9626 | 9716 | c17:I:0096 |
| fam:src:F.2.3 | 01RD | proposition | 9716 | 9781 | c17:I:0097 |
| fam:src:F.3.1 | 01RE | theorem | 9781 | 9862 | c17:I:0098 |
| fam:src:F.3.2 | 01RF | proposition | 9862 | 9918 | c17:I:0099 |
| fam:src:F.3.3 | 01RG | proposition | 9918 | 9962 | c17:I:0100 |
| fam:src:D.1.1 | 01QR | proposition | 9962 | 10021 | c17:I:0101 |
| fam:src:D.1.2 | 01QS | proposition | 10021 | 10104 | c17:I:0102 |
| fam:src:D.1.3 | 01QT | theorem | 10104 | 10152 | c17:I:0103 |
| I:def:Hermitian-form | IP03 | definition | 10152 | 10169 | c17:I:0104 |
| fam:src:D.1.4 | 01QU | proposition | 10169 | 10229 | c17:I:0105 |
| fam:src:D.1.5 | 01QV | proposition | 10229 | 10275 | c17:I:0106 |
| fam:src:D.1.6 | 01QW | theorem | 10275 | 10371 | c17:I:0107 |
| fam:src:D.1.7 | 01QX | proposition | 10371 | 10418 | c17:I:0108 |
| fam:src:D.2.1 | 01QY | proposition | 10418 | 10451 | c17:I:0109 |
| fam:src:D.2.2 | 01QZ | proposition | 10451 | 10496 | c17:I:0110 |
| fam:src:D.2.3 | 01R0 | theorem | 10496 | 10571 | c17:I:0111 |
| fam:src:C.3.1 | 01QM | proposition | 10571 | 10617 | c17:I:0112 |
| fam:src:C.3.2 | 01QN | proposition | 10617 | 10661 | c17:I:0113 |
| fam:src:C.3.3 | 01QO | remark | 10661 | 10674 | c17:I:0114 |
| fam:src:C.3.4 | 01QP | proposition | 10674 | 10711 | c17:I:0115 |
| fam:src:C.4.1 | 01QQ | theorem | 10711 | 10804 | c17:I:0116 |
| push:src:E.3.1 | 033I | proposition | 10804 | 10935 | c17:I:0117 |
| inv:D1.2 | 01SN | proposition | 10935 | 11058 | c17:I:0118 |
| I:def:coarse-log-cotangent | PI17 | definition | 11058 | 11076 | c17:I:0119 |
| inv:A1.0 | 01RQ | cited | 11076 | 11090 | c17:I:0120 |
| I:root-coarse-comparison | PI10 | proposition | 11090 | 11156 | c17:I:0121 |
| inv:A1.1 | 01RR | proposition | 11156 | 11211 | c17:I:0122 |
| inv:A1.2 | 01RS | proposition | 11211 | 11288 | c17:I:0123 |
| I:def:finite-coordinates | PI07 | definition | 11288 | 11304 | c17:I:0124 |
| inv:A2.3 | 01RW | proposition | 11304 | 11359 | c17:I:0125 |
| inv:A2.1 | 01RU | proposition | 11359 | 11442 | c17:I:0126 |
| inv:A2.2 | 01RV | proposition | 11442 | 11523 | c17:I:0127 |
| pub:I:residue-kernel-rank | PI00 | lemma | 11523 | 11617 | c17:I:0128 |
| inv:A2.4 | 01RX | proposition | 11617 | 11678 | c17:I:0129 |
| inv:A1.3 | 01RT | proposition | 11678 | 11716 | c17:I:0130 |
| inv:A3.1 | 01RY | proposition | 11716 | 11755 | c17:I:0131 |
| inv:A3.2 | 01RZ | proposition | 11755 | 11802 | c17:I:0132 |
| inv:A4.1 | 01S0 | proposition | 11802 | 11878 | c17:I:0133 |
| inv:A4.2 | 01S1 | proposition | 11878 | 11921 | c17:I:0134 |
| I:def:hodge-conventions | PI13 | definition | 11921 | 11942 | c17:I:0135 |
| inv:C1.1 | 01SA | proposition | 11942 | 11983 | c17:I:0136 |
| inv:C1.2 | 01SB | proposition | 11983 | 12025 | c17:I:0137 |
| I:def:BC-Aeppli | PI14 | definition | 12025 | 12042 | c17:I:0138 |
| inv:C2.1 | 01SC | proposition | 12042 | 12101 | c17:I:0139 |
| inv:C2.2 | 01SD | proposition | 12101 | 12139 | c17:I:0140 |
| inv:C3.1 | 01SE | proposition | 12139 | 12243 | c17:I:0141 |
| inv:C3.2 | 01SF | proposition | 12243 | 12341 | c17:I:0142 |
| I:def:BC-generators | PI15 | definition | 12341 | 12365 | c17:I:0143 |
| inv:C3.3 | 01SG | proposition | 12365 | 12448 | c17:I:0144 |
| inv:C3.4 | 01SH | proposition | 12448 | 12485 | c17:I:0145 |
| inv:C3.5 | 01SI | proposition | 12485 | 12517 | c17:I:0146 |
| inv:C3.6 | 01SJ | cited | 12517 | 12557 | c17:I:0147 |
| inv:C3.7 | 01SK | proposition | 12557 | 12657 | c17:I:0148 |
| I:rem:coefficient-sources | PI16 | remark | 12657 | 12688 | c17:I:0149 |
| inv:C3.8 | 01SL | proposition | 12688 | 13223 | c17:I:0150 |
| inv:C3.8:operator-comparison | 03LI | proposition | 13223 | 13312 | c17:I:0151 |
| wb:rem:bcpr-literal-gauge | 03CT | remark | 13312 | 13327 | c17:I:0152 |
| wb:rem:bcpr-global-gauge-boundary | 03CS | remark | 13327 | 13370 | c17:I:0153 |
| inv:D4.1 | 01SO | proposition | 13370 | 13416 | c17:I:0154 |
| inv:D4.2 | 01SP | proposition | 13416 | 13470 | c17:I:0155 |
| inv:D4.3 | 01SQ | proposition | 13470 | 13551 | c17:I:0156 |
| inv:D4.4 | 01SR | proposition | 13551 | 13772 | c17:I:0157 |
| inv:D4.5 | 01SS | proposition | 13772 | 13869 | c17:I:0158 |
| push:src:E.2.2 | 0335 | proposition | 13869 | 13898 | c17:I:0159 |
| push:src:E.2.3 | 033B | proposition | 13898 | 13957 | c17:I:0160 |
| I:def:circle-quotient-conventions | IP06 | definition | 13957 | 13967 | c17:I:0161 |
| mapsI:src:A.1.1 | 02PA | proposition | 13967 | 14038 | c17:I:0162 |
| I:rem:circle-character-comparison | IP08 | remark | 14038 | 14054 | c17:I:0163 |
| mapsI:src:A.1.2 | 02PB | proposition | 14054 | 14129 | c17:I:0164 |
| I:lem:cusp-fundamental-group | IP07 | lemma | 14129 | 14157 | c17:I:0165 |
| mapsI:src:A.1.3 | 02PC | proposition | 14157 | 14224 | c17:I:0166 |
| mapsI:src:A.2.1 | 02PD | theorem | 14224 | 14278 | c17:I:0167 |
| I:def:real-period-data | IP04 | definition | 14278 | 14301 | c17:I:0168 |
| fam:src:B.4.2 | 01QG | proposition | 14301 | 14371 | c17:I:0169 |
| mapsI:src:A.3.1 | 02PE | proposition | 14371 | 14411 | c17:I:0170 |
| I:def:real-representatives | IP05 | definition | 14411 | 14437 | c17:I:0171 |
| mapsI:src:A.3.2 | 02PF | theorem | 14437 | 14644 | c17:I:0172 |
| mapsI:src:A.3.3 | 02PG | theorem | 14644 | 14707 | c17:I:0173 |
| mapsI:src:A.3.4 | 02PH | proposition | 14707 | 14753 | c17:I:0174 |
| push:src:C.3.5 | 0322 | proposition | 14753 | 15019 | c17:I:0175 |
| I:monodromy-fundamental-set | 0001 | proposition | 15019 | 15088 | c17:I:0176 |
| ari:C.2.1 | 000L | proposition | 15088 | 15145 | c17:I:0177 |
| ari:C.2.2 | 000M | corollary | 15145 | 15159 | c17:I:0178 |
| I:real-affine-corrections | IA20 | remark | 15159 | 15191 | c17:I:0179 |
| night:P2.1 | 02R9 | theorem | 15191 | 15242 | c17:I:0180 |
| night:P2.3 | 02RD | theorem | 15242 | 15301 | c17:I:0181 |
| night:P2.4 | 02RE | theorem | 15301 | 15414 | c17:I:0182 |
| night:P2.5 | 02RF | theorem | 15414 | 15430 | c17:I:0183 |
| night:P2.6 | 02RG | theorem | 15430 | 15497 | c17:I:0184 |
| push:src:B.4.33 | 0313 | theorem | 15497 | 15548 | c17:I:0185 |
| night:P2.8 | 02RI | theorem | 15548 | 15566 | c17:I:0186 |
| night:P2.9 | 02RJ | theorem | 15566 | 15617 | c17:I:0187 |
| I:def:boundary-coordinates | PT08 | definition | 15617 | 15625 | c17:I:0188 |
| push:src:D.1.1 | 032A | proposition | 15625 | 15659 | c17:I:0189 |
| push:src:D.1.2 | 032B | lemma | 15659 | 15747 | c17:I:0190 |
| push:src:D.1.3 | 032C | theorem | 15747 | 15783 | c17:I:0191 |
| push:src:D.2.1 | 032D | lemma | 15783 | 15865 | c17:I:0192 |
| push:src:D.2.2 | 032E | proposition | 15865 | 15893 | c17:I:0193 |
| push:src:D.2.3 | 032F | theorem | 15893 | 15974 | c17:I:0194 |
| push:src:D.2.4 | 032G | proposition | 15974 | 16041 | c17:I:0195 |
| push:src:D.3.1 | 032H | theorem | 16041 | 16189 | c17:I:0196 |
| push:src:D.3.2 | 032I | corollary | 16189 | 16216 | c17:I:0197 |
| push:src:D.4.1 | 032J | proposition | 16216 | 16264 | c17:I:0198 |
| push:src:D.4.2 | 032K | proposition | 16264 | 16330 | c17:I:0199 |
| push:src:D.4.3 | 032L | proposition | 16330 | 16383 | c17:I:0200 |
| push:src:D.4.4 | 032M | proposition | 16383 | 16436 | c17:I:0201 |
| push:src:D.4.5 | 032N | proposition | 16436 | 16594 | c17:I:0202 |
| push:src:D.4.6 | 032O | remark | 16594 | 16620 | c17:I:0203 |
| push:src:D.4.7 | 032P | proposition | 16620 | 16662 | c17:I:0204 |
| push:src:D.4.8 | 032Q | proposition | 16662 | 16739 | c17:I:0205 |
| I:def:pinching-data | PT01 | definition | 16739 | 16755 | c17:I:0206 |
| fam:src:E.1.1 | 01R1 | proposition | 16755 | 16826 | c17:I:0207 |
| I:def:smoothing-section | PT06 | definition | 16826 | 16834 | c17:I:0208 |
| fam:src:E.1.3 | 01R3 | proposition | 16834 | 16903 | c17:I:0209 |
| push:src:A.1.1 | 02ZH | proposition | 16903 | 16949 | c17:I:0210 |
| push:src:A.1.2 | 02ZI | theorem | 16949 | 17092 | c17:I:0211 |
| fam:src:E.1.4 | 01R4 | proposition | 17092 | 17190 | c17:I:0212 |
| fam:src:E.1.5 | 01R5 | remark | 17190 | 17197 | c17:I:0213 |
| fam:src:E.2.1 | 01R6 | proposition | 17197 | 17343 | c17:I:0214 |
| push:src:A.2.1 | 02ZJ | proposition | 17343 | 17415 | c17:I:0215 |
| push:src:A.2.2 | 02ZK | theorem | 17415 | 17522 | c17:I:0216 |
| night:P2.10 | 02RA | theorem | 17522 | 17580 | c17:I:0217 |
| push:src:A.2.3 | 02ZL | proposition | 17580 | 17593 | c17:I:0218 |
| push:src:A.2.4 | 02ZM | theorem | 17593 | 17826 | c17:I:0219 |
| push:src:A.2.5 | 02ZN | proposition | 17826 | 17990 | c17:I:0220 |
| push:src:A.3.1 | 02ZO | lemma | 17990 | 18072 | c17:I:0221 |
| night:P2.11 | 02RB | theorem | 18072 | 18147 | c17:I:0222 |
| I:Euler-zero-pinching-smoothing | PT02 | proposition | 18147 | 18164 | c17:I:0223 |
| push:src:A.3.3 | 02ZQ | proposition | 18164 | 18220 | c17:I:0224 |
| push:src:A.4.1 | 02ZR | proposition | 18220 | 18292 | c17:I:0225 |
| push:src:A.4.2 | 02ZS | proposition | 18292 | 18401 | c17:I:0226 |
| push:src:A.4.3 | 02ZT | proposition | 18401 | 18445 | c17:I:0227 |
| push:src:A.4.4 | 02ZU | proposition | 18445 | 18480 | c17:I:0228 |
| push:src:A.4.6 | 02ZW | proposition | 18480 | 18565 | c17:I:0229 |
| push:src:A.4.7 | 02ZX | theorem | 18565 | 18706 | c17:I:0230 |
| push:src:A.4.8 | 02ZY | theorem | 18706 | 18933 | c17:I:0231 |
| push:src:A.4.9 | 02ZZ | proposition | 18933 | 19082 | c17:I:0232 |
| push:src:A.4.5 | 02ZV | remark | 19082 | 19097 | c17:I:0233 |
| push:src:B.1.1 | 0300 | proposition | 19097 | 19182 | c17:I:0234 |
| push:src:B.1.2 | 0301 | theorem | 19182 | 19305 | c17:I:0235 |
| push:src:B.2.1 | 0302 | proposition | 19305 | 19412 | c17:I:0236 |
| push:src:B.2.3 | 0304 | corollary | 19412 | 19458 | c17:I:0237 |
| push:src:B.3.1 | 0305 | theorem | 19458 | 19533 | c17:I:0238 |
| push:src:B.3.2 | 0306 | proposition | 19533 | 19578 | c17:I:0239 |
| push:src:B.3.3 | 0307 | proposition | 19578 | 19641 | c17:I:0240 |
| push:src:B.3.4 | 0308 | theorem | 19641 | 19910 | c17:I:0241 |
| push:src:B.3.5 | 0309 | corollary | 19910 | 19968 | c17:I:0242 |
| push:src:B.3.6 | 030A | proposition | 19968 | 20158 | c17:I:0243 |
| push:src:B.3.7 | 030B | proposition | 20158 | 20359 | c17:I:0244 |
| push:src:B.3.8 | 030C | proposition | 20359 | 20432 | c17:I:0245 |
| I:finite-connector-two-logarithms | PT09 | remark | 20432 | 20448 | c17:I:0246 |
| push:src:B.4.2 | 030O | theorem | 20448 | 20542 | c17:I:0247 |
| push:src:B.4.3 | 030Z | theorem | 20542 | 20589 | c17:I:0248 |
| push:src:B.4.5 | 0315 | theorem | 20589 | 20706 | c17:I:0249 |
| push:src:B.4.6 | 0316 | proposition | 20706 | 20879 | c17:I:0250 |
| I:essential-punctured-isomorphism | PT03 | remark | 20879 | 20889 | c17:I:0251 |
| push:src:B.4.7 | 0317 | proposition | 20889 | 21104 | c17:I:0252 |
| I:elliptic-bundle-primary-comparisons | PT10 | remark | 21104 | 21110 | c17:I:0253 |
| I:normal-degree-triple-section | PT11 | remark | 21110 | 21120 | c17:I:0254 |
| I:generic-torus-simplicity | PT12 | proposition | 21120 | 21154 | c17:I:0255 |
| I:noncompactifiable-distinguished-orbit | PT04 | remark | 21154 | 21160 | c17:I:0256 |
| push:src:B.4.8 | 0318 | proposition | 21160 | 21331 | c17:I:0257 |
| I:individual-normal-winding | PT13 | remark | 21331 | 21337 | c17:I:0258 |
| push:src:B.4.9 | 0319 | proposition | 21337 | 21529 | c17:I:0259 |
| push:src:B.4.10 | 030E | proposition | 21529 | 21787 | c17:I:0260 |
| push:src:B.4.11 | 030F | proposition | 21787 | 22013 | c17:I:0261 |
| push:src:B.4.12 | 030G | proposition | 22013 | 22215 | c17:I:0262 |
| I:quadric-parabolic-euler | PT14 | remark | 22215 | 22226 | c17:I:0263 |
| push:src:B.4.13 | 030H | proposition | 22226 | 22352 | c17:I:0264 |
| I:indexed-core-quotient | PT15 | lemma | 22352 | 22365 | c17:I:0265 |
| push:src:B.4.14 | 030I | proposition | 22365 | 22534 | c17:I:0266 |
| push:src:B.4.15 | 030J | proposition | 22534 | 22792 | c17:I:0267 |
| I:lifted-arc-central-cycle | PT16 | remark | 22792 | 22798 | c17:I:0268 |
| push:src:B.4.16 | 030K | proposition | 22798 | 22917 | c17:I:0269 |
| push:src:B.4.17 | 030L | proposition | 22917 | 23005 | c17:I:0270 |
| I:Hopf-invariant-cycle-comparison | PT17 | remark | 23005 | 23017 | c17:I:0271 |
| push:src:B.4.18 | 030M | proposition | 23017 | 23234 | c17:I:0272 |
| I:two-axial-model-comparison | PT18 | remark | 23234 | 23242 | c17:I:0273 |
| push:src:B.4.19 | 030N | proposition | 23242 | 23483 | c17:I:0274 |
| push:src:B.4.20 | 030P | proposition | 23483 | 23690 | c17:I:0275 |
| push:src:B.4.21 | 030Q | proposition | 23690 | 23976 | c17:I:0276 |
| push:src:B.4.22 | 030R | proposition | 23976 | 24120 | c17:I:0277 |
| push:src:B.4.23 | 030S | proposition | 24120 | 24296 | c17:I:0278 |
| push:src:B.4.24 | 030T | proposition | 24296 | 24530 | c17:I:0279 |
| push:src:B.4.25 | 030U | proposition | 24530 | 24703 | c17:I:0280 |
| I:Hopf-ray-blowup-comparisons | PT19 | remark | 24703 | 24717 | c17:I:0281 |
| push:src:B.4.26 | 030V | proposition | 24717 | 24897 | c17:I:0282 |
| push:src:B.4.27 | 030W | proposition | 24897 | 25107 | c17:I:0283 |
| push:src:B.4.28 | 030X | proposition | 25107 | 25400 | c17:I:0284 |
| I:vertical-divisor-adjunction | PT05 | remark | 25400 | 25413 | c17:I:0285 |
| push:src:B.4.29 | 030Y | proposition | 25413 | 25624 | c17:I:0286 |
| push:src:B.4.30 | 0310 | proposition | 25624 | 25661 | c17:I:0287 |
| push:src:B.4.31 | 0311 | proposition | 25661 | 25888 | c17:I:0288 |
| push:src:B.4.32 | 0312 | proposition | 25888 | 25943 | c17:I:0289 |
| I:zero-loop-essential-translation | PT07 | remark | 25943 | 25955 | c17:I:0290 |
| inv:B1.1 | 01S3 | proposition | 25955 | 26026 | c17:I:0291 |
| inv:B1.2 | 01S4 | proposition | 26026 | 26078 | c17:I:0292 |
| inv:B2.1 | 01S5 | proposition | 26078 | 26124 | c17:I:0293 |
| inv:B2.2 | 01S6 | proposition | 26124 | 26200 | c17:I:0294 |
| I:small-multiplicity-pairs | PI18 | remark | 26200 | 26224 | c17:I:0295 |
| I:lem:cusp-tube-contraction | PI19 | lemma | 26224 | 26270 | c17:I:0296 |
| inv:B3.1 | 01S7 | proposition | 26270 | 26383 | c17:I:0297 |
| inv:B3.2 | 01S8 | proposition | 26383 | 26444 | c17:I:0298 |
| inv:B3.3 | 01S9 | proposition | 26444 | 26642 | c17:I:0299 |
| ari:C.5.1 | 000U | cited | 26642 | 26696 | c17:I:0300 |
| I:global-height-convention | IA25 | remark | 26696 | 26703 | c17:I:0301 |
| ari:C.6.1 | 000V | proposition | 26703 | 26774 | c17:I:0302 |
| ari:C.6.2 | 000W | proposition | 26774 | 26807 | c17:I:0303 |
| ari:C.6.3 | 000X | proposition | 26807 | 26920 | c17:I:0304 |
| I:CM-height-sizes | IA02 | remark | 26920 | 26944 | c17:I:0305 |
| ari:C.6.4 | 000Y | proposition | 26944 | 27012 | c17:I:0306 |
| ari:C.6.5 | 000Z | proposition | 27012 | 27105 | c17:I:0307 |
| I:rank-period-pairing | IA26 | remark | 27105 | 27117 | c17:I:0308 |
| ari:C.6.R1 | 0010 | proposition | 27117 | 27178 | c17:I:0309 |
| I:CM-coefficient-series | IA08 | lemma | 27178 | 27246 | c17:I:0310 |
| ari:C.6.R2 | 0011 | proposition | 27246 | 27444 | c17:I:0311 |
| ari:C.6.R3 | 0012 | proposition | 27444 | 27517 | c17:I:0312 |
| I:analytic-leading-quotients | IA04 | remark | 27517 | 27534 | c17:I:0313 |
| ari:C.6.R4 | 0013 | cited | 27534 | 27601 | c17:I:0314 |
| I:ordinary-CM-scope | IA05 | remark | 27601 | 27638 | c17:I:0315 |
| ari:C.6.R5 | 0014 | proposition | 27638 | 27985 | c17:I:0316 |
| ari:C.6.T1 | 0015 | proposition | 27985 | 28042 | c17:I:0317 |
| ari:C.6.T2 | 0016 | proposition | 28042 | 28138 | c17:I:0318 |
| I:number-field-period | IA06 | remark | 28138 | 28159 | c17:I:0319 |
| ari:C.8.6 | 001T | proposition | 28159 | 28236 | c17:I:0320 |
| ari:C.8.7 | 001U | proposition | 28236 | 28295 | c17:I:0321 |
| ari:C.8.8 | 001V | proposition | 28295 | 28351 | c17:I:0322 |
| I:current-convention | IA07 | definition | 28351 | 28360 | c17:I:0323 |
| ari:C.8.9 | 001W | proposition | 28360 | 28467 | c17:I:0324 |
| ari:C.8.10 | 001K | proposition | 28467 | 28545 | c17:I:0325 |
| I:critical-point-convention | IA27 | remark | 28545 | 28551 | c17:I:0326 |
| I:cusp-zero-equation | IA09 | lemma | 28551 | 28587 | c17:I:0327 |
| ari:C.8.12 | 001M | proposition | 28587 | 28647 | c17:I:0328 |
| ari:C.8.13 | 001N | proposition | 28647 | 28703 | c17:I:0329 |
| ari:C.8.14 | 001O | proposition | 28703 | 29049 | c17:I:0330 |
| ari:C.8.15 | 001P | proposition | 29049 | 29145 | c17:I:0331 |
| push:section:E.4 | 034N | remark | 29145 | 29158 | c17:I:0332 |
| I:algebraic-period-coordinates | IA10 | definition | 29158 | 29178 | c17:I:0333 |
| ari:C.7.1 | 0017 | proposition | 29178 | 29289 | c17:I:0334 |
| ari:C.7.2 | 001B | proposition | 29289 | 29351 | c17:I:0335 |
| I:motivic-dimension-input | IA11 | remark | 29351 | 29369 | c17:I:0336 |
| ari:C.7.3 | 001C | proposition | 29369 | 29465 | c17:I:0337 |
| I:compact-period-relation | IA19 | lemma | 29465 | 29512 | c17:I:0338 |
| I:CM-theta-metric-convention | IA28 | remark | 29512 | 29520 | c17:I:0339 |
| ari:C.7.6 | 001F | proposition | 29520 | 29600 | c17:I:0340 |
| ari:C.7.7 | 001G | cited | 29600 | 29660 | c17:I:0341 |
| I:theta-lift-transport | IA12 | remark | 29660 | 29686 | c17:I:0342 |
| I:Gaussian-comparison | IA13 | remark | 29686 | 29770 | c17:I:0343 |
| ari:C.7.8 | 001H | cited | 29770 | 29811 | c17:I:0344 |
| I:CM-compact-comparison | IA14 | remark | 29811 | 29840 | c17:I:0345 |
| ari:C.7.9 | 001I | proposition | 29840 | 29986 | c17:I:0346 |
| I:compact-slope-graph | IA15 | remark | 29986 | 30015 | c17:I:0347 |
| I:CM-enlargement-coordinates | IA16 | definition | 30015 | 30026 | c17:I:0348 |
| ari:C.7.10 | 0018 | proposition | 30026 | 30304 | c17:I:0349 |
| I:CM-real-period-basis | IA17 | remark | 30304 | 30323 | c17:I:0350 |
| ari:C.7.11 | 0019 | proposition | 30323 | 30552 | c17:I:0351 |
| ari:C.7.12 | 001A | proposition | 30552 | 31003 | c17:I:0352 |
| night:P5.7 | 02YS | remark | 31003 | 31050 | c17:I:0353 |
| fam:src:A.2.1 | 01Q1 | proposition | 31050 | 31247 | c17:I:0354 |
| fam:src:A.4.2 | 01Q4 | proposition | 31247 | 31473 | c17:I:0355 |
| I:standard-deformation-credit | PI11 | remark | 31473 | 31484 | c17:I:0356 |
| push:src:E.2.1 | 032U | theorem | 31484 | 31840 | c17:I:0357 |
| I:ordinary-tangent-sheaves | PI12 | definition | 31840 | 31868 | c17:I:0358 |
| night:P5.1 | 02YM | theorem | 31868 | 31898 | c17:I:0359 |
| night:P5.2 | 02YN | theorem | 31898 | 31988 | c17:I:0360 |
| night:P5.5 | 02YQ | theorem | 31988 | 32081 | c17:I:0361 |
| night:P5.6 | 02YR | theorem | 32081 | 32260 | c17:I:0362 |
