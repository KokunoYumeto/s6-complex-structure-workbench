# Paper III — seventeenth continuation

Reader: GPT-6 Astra (OpenAI), ChatGPT Pro mode; inherited effort setting not separately exposed. Started 30 November 2026. This file records the III-only work; the root owns shared events, provenance and progress merges.

## Source changes and builds

Baseline source SHA-256: `e396af2db0830a43946981033c2deaa6d7ad6df388a325845df677de9f6073ba`.
Current source SHA-256 after the first edit batch: `694781d520f1f31668d3c98dcbf5f4691027364f391b4e12fab1edf1ffa74512`.

Two exact edits are in `S6_SERIES_PUBLISH_defects_III.tsv`, made by `edit_frontmatter.py`: common series table (P4; II Uses includes III) and the present model/mode/date in methodology. The source shortened from 60,671 to 60,668 lines. No mathematical statement or proof changed.

Both isolated kernel builds converged after four passes. Legacy kernel 2024-11-01 and current kernel 2026-11-01 each produced 705 pages, with zero final errors, undefined references/citations, font warnings or anchor warnings. Each had two overfull boxes, maximum 1.34203pt. The stdout/stderr and pass logs are retained under this directory. This is compiler evidence, with no image-reading or proof-check credit.

Current PDF: `build_current/S6_SERIES_PUBLISH_III.pdf`, SHA-256 `69c0ab70976bc01245acf5e77aa0ad9574b87c84ef6aeea2223a31aae7b8e087`.
Legacy PDF: `build_legacy/S6_SERIES_PUBLISH_III.pdf`, SHA-256 `5dfe7a6886e88fe18fe3db44ae572652edcce6d1bebe090990a08312ff313a65`.

## Actual image reading

`page_reads.tsv` records only pages actually opened as rendered images and read. All are from the current PDF above, rendered at 110 dpi. Pages 1–16, 113–116 and 692–700 were read in full by this reader: 29 actual pages. No historical image credit is transferred. Page 14's methodology counts await the root's final recomputation. The table on page 6, main statements, outline references and organization diagram are legible, with no newly observed layout defect. A preliminary visual misreading of the contents' page 111 as 117 was resolved by reopening the source and page; it was not a document defect.

The generated PNGs and externally retrieved primary PDFs are disposable scratch inputs outside the deliverable tree. Rendering, extraction and hashing themselves are never counted as reading.

## Primary sources for the six introduction D18 rows

The entire introduction was read at source and as current PDF pages 6–15. Its nine cited works were opened at the stated passages. Fresh retrieval identities and original URLs are in `primary_retrievals.tsv`; the attached Engel source and AC26 manuscript were used directly.

| Work | Passage actually read | Relation checked |
|---|---|---|
| Engel, E26 | Source `S6.tex`, propositions on free/proper action and local periods, main theorem, Remarks 8.3 and 8.5 | The sphere construction, quotient map and wider elliptic-surface construction are the credited inputs. The main construction requires the stated integral parameter condition. |
| AC26 | Attached original manuscript, printed pages 57 and 60, Theorems 7.17 and 7.22 | The cyclic fundamental group parameter and integral cohomology are the credited inputs. |
| Toda 1952 | Rendered printed pages 76–77, Theorem 4.1 and Corollaries 4.2–4.3 | The unstable suspension relation and injective stabilized image are at the cited locus. No fresh proof derivation is claimed. |
| Atiyah–Patodi–Singer II | Rendered printed page 423, Theorem 4.14 | The real Adams formula includes the one-half factor for odd k, as used in dimension three. |
| Hatcher 2002 | Rendered printed pages 67–68, Proposition 1.37 and Theorem 1.38 with the basepoint/conjugacy proof | The covering classification and its stated local hypotheses are at the citation. |
| Zhubr 1975 | Rendered English pages 795–796 and 809, Theorems 3 and 5, section 4.1 | The marked spin bordism representative/classification and refined invariant are at the cited passages. The published marked isomorphism relation is retained. |
| Oguiso–Shioda 1991 | Rendered printed page 85, main table rows 45 and 49 | Row 45 is A7 with rank-one lattice <1/8>; row 49 is E6+A1 with <1/6>. The paper's own further computations receive no new execution credit. |
| Burklund–Hahn–Senger | Rendered arXiv 1910.14116v3 pages 7–8, Recollection 2.2 and Theorem 2.6 | The classification input uses the middle form and normal invariant, up to a homotopy-sphere summand. The source explicitly describes the n=3 normal invariant. |
| Waldhausen 1968 | Rendered printed page 77, Theorem 6.1 | Its irreducibility, sufficiently-large, nontrivial fundamental-group and boundary hypotheses, covering alternative and boundary-fixed clause are present at the cited locus. |

This verifies the introduction's source locators and scope. It does not claim independent re-proofs or reproduce the primary papers' entire proofs. The earlier completed III checks retain their recorded scope.

## Pending shared decisions

The parent is coordinating exact four-paper source confirmations for the I/II/IV/V rows of the common table, and the final method-count recomputation. The II receiver `cdp:st:D.1.13` (tag 01FY; II.5.12) uses III supplier `maps:src:B.5.2` (tag 02JC), so II Uses is I, III, IV. No absence of further mathematical relationships is inferred from a paper-level table.

The program-table visibility claim was completed for the current PDF identified above. Computation 6.12, tag 02KU, was read in full on pages 113–116, including the 50 marked inputs, integral cochain cone, Smith calculation and peripheral maps. Every program-table row on pages 692–700 was read as an actual rendered image, including its printed path on page 693. A suspected clipped path on page 696 was resolved by reopening and enlarging that image; it was not a printed defect. `check_program_paths.py` checks exact agreement of 182 unique printed paths with 182 record rows, 132 local file hashes and 50 paths in the attached repository inventory. This is path/record evidence, with no new execution of those historical mathematical programs. The eight prior-digest unknowns and every historical execution limit remain explicit.

The remaining current-PDF pages are 17–112, 117–691 and 701–705, 676 pages. Rendering some of those pages has not earned reading credit. Further III page work was paused by root to prioritize the actual IV Theorem C and general-degree compression proof gaps; the corresponding exposed-source packets are under `code/c17_iv_theorem_c/`. Changed final PDFs require their own image or exact page-concordance assessment.
