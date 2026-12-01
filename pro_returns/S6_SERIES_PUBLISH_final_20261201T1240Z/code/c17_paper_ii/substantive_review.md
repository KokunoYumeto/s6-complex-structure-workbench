# Paper II: continuation 17 review

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; inherited effort setting not separately exposed. Work date: 30 November 2026. This is a scoped account of work actually performed, with outstanding whole-paper criteria stated separately.

## Result and remaining work

The 27 reading findings have individual decisions in `finding_dispositions.tsv`. Twenty-five have been addressed in the source or retained with an explicit reason. P9 and T2 await the root's final cross-paper reference regeneration and receiving-use verification. The edits and no-change decisions are recorded under their finding IDs in `S6_SERIES_PUBLISH_defects_II.tsv`; `new_defects.tsv` contains this continuation's rows. These tables contain exact old and new text.

The D26/D27 whole-text pass remains open. This continuation has already checked several relevant parameter endpoints and identifications, but those local checks do not establish paper-wide completion. No later defect type is present in the supplied 27-type register. The inherited 5,876 unit criteria are a historical gate, not evidence that the newly requested D26/D27 pass has occurred.

Current and legacy kernels have successfully built the corrected source in isolated directories. The current kernel is 2026-11-01 and the legacy kernel is 2024-11-01. Exact build summaries are under `code/c17_build/`. The source has remained at 787 pages through the first three batches. One overfull box is reported, 0.89041pt; none exceeds 2pt. There are no unresolved-reference, missing-font or missing-character diagnostics in those completed builds. The final cross-paper regeneration will require another build and image review of its changed pages.

## Mathematical corrections and exact comparisons

### The nodal-product cohomology range: P13

The complete proposition `cdp:st:B1`, its normalization/descent proof and the sheaf definitions were read before making the change. The original final sentence asserted that both the conormal and torsion-free cotangent section spaces vanish precisely when the descent scalar is different from one. The table already gives a different result: the torsion-free quotient has no sections for every nonzero scalar.

On the constant descent complex the map is multiplication by `1-lambda`. Its kernel has dimension one at lambda=1 and zero otherwise. The conormal is the structure sheaf, so this is its section dimension. The torsion-free quotient injects into the normalization differential sheaf; the two product factors used in the proof have no global differential sections in the indicated directions. The table gives its H0 as zero for the entire allowed range. The corrected sentence states these two ranges separately and preserves the ambient H0 dimension one.

The fresh program `recompute_reading_corrections.py` checks the descent map at lambda=1, -1, 1/3 and a generic nonzero scalar and computes the product cohomology lists `(d,d,0)`, `(0,1+d,d)` and `(1,1+d,d)`. The program was written and executed after reading the proof. It is a computational comparison, with no blind independent re-proof credit.

The notation changes P2/P12 preserve the same normalization map and sheaf morphisms. The normalization is now N_S; the torsion and its ambient inverse image are T and K, as in Definition 7.1. The canonical-bundle symbols retain their existing use.

### The tacnode quadratic matrix: P16

The full `night:P4R.16` statement and proof were read and compared with the edited paragraph. For

`Q = t^2 a z^2 + (kappa+t b) z h + c h^2`,

the symmetric coefficient matrix M has off-diagonal entries `(kappa+t b)/2`, while the Hessian is H=2M. Consequently `det(H)=4 det(M)`, `det(M)(0)=-kappa^2/4` and `det(H)(0)=-kappa^2`.

The literal old Hessian constant was correct. The defect was the sentence's additional convention clause, which blended the Hessian and coefficient-matrix conventions. The new text consistently names M and gives its constant term. The rank-one argument still forces kappa=0 and the rest of the proof is unchanged. The fresh symbolic calculation verifies all three identities and records the comparison explicitly.

### Real and imaginary period constraints: P18

The receiving calculation in `wb:thm:uniform-nontorsion-audit` uses both parts of the complex relation. Writing `xi=c/2+ir` and `upsilon=d/2+is`, twice its real part is `c tau_I+d mu_I=0`. Its imaginary part is `r tau_I+s mu_I=0`. The third pairing equation contains the additional term `-2(r tau_I+s mu_I)`; eliminating it gives `c tau_R+d mu_R=b`.

The new wording names both real and imaginary parts. The conclusion is preserved. The fresh real-variable expansion verifies the elimination exactly. This event is scoped to the displayed calculation and its inverse implications; it does not claim a new independent proof of the complete uniform non-torsion theorem.

### The point-then-quartic operation: P22

The receiving compact-occurrence paragraph in `cdp:st:C.2.UN.35` and the supplier's blowup comparison were read. Blowing up a point in the threefold changes the reduced-support Euler number by `e(P2)-1=2`. Blowing up a smooth genus-three curve changes it by `e(P1)e(C)-e(C)=-4`. The lowering operation in Proposition 40.5 is the composition, with total change -2.

The source now says “point-then-quartic operations” at the receiving use. It retains the original birational maps, minimal normalization model and cofinality argument. The new program recomputes the three numerical changes directly.

### The divisor-vanishing premise: P10

The CDP98 primary source Proposition 1.1 and Corollaries 1.2/1.3 were read from the supplied source, together with the complete corrected `cdp:st:E17` proof and the receiving Proposition 3.2. The smooth connected Y in that application has one irreducible component and no embedded associated components. The nonzero effective divisor D meets that component. Thus the corrected divisor-twisting result supplies the premise needed by Corollary 1.3 at this use. The added sentence states this exact substitution and hypothesis check.

The corrected E17 proof identifies the graph fibre with the Cartier divisor by `y -> (y,c)` and inverse projection; locally both rings are `O_Y/(a v_c-b u_c)`. This is the existing complete proof, not a newly invented replacement. The image review also found its proposition heading stranded at the bottom of page 29; a five-baseline reservation moves the heading together with its statement to page 30.

### Euler/conductor endpoint and equality references: P1/P20

The existing doubled-nodal example has a ruled normalization over an elliptic curve and elliptic conductor/image curves. Their Euler numbers vanish, giving support Euler number zero; every transverse germ is A1 and the two-image-curve case occurs. Added references at `night:P4R.13` and `night:P4.40` identify these exact endpoints. The text does not claim that this one example realizes both alternatives of the first proposition.

At equation 44.25, the second equality uses equation 14.11 with `R=D_red`. The following sentence now identifies that substitution. The separate bound counting distinct rational curves still supplies the inequality. The computation and its cited supplier were read at these loci.

## Published-source findings

### P19: vector fields

The mathematical correction in `inv:E2.4` is retained. The supplied 108-page AC26 primary PDF was opened at Remark 1.2 and Remark 9.26. The first is on printed/physical page 4, although Paper II had said page 2; the second is on page 83. Both body and hidden statement metadata now use those exact locators. This is a locator correction to a retained mathematical claim, not a new independent derivation of the comb tangent-field formula.

The common normalization-criterion locator was also checked in that primary PDF. Lemma 10.3, Theorem 10.5 and section 10.4 occupy the stated pages 87–90. The main statement and known/new table now use the same locator.

### P21: Fujimoto's cover

The complete Hopf-threefold proposition `prop:II:multiple-elliptic-hopf-threefold` and proof were read. The primary Fujimoto facsimile was opened at the definition on pages 91–92, the proof of Theorem 2.8 on page 96, Corollary 2.10 on pages 96–97 and Example 3.4 on page 99. The theorem's scope admits the compact smooth contraction quotient H_m used in Paper II.

The explicit map is `[a,b,c] -> [a^m:b:c]`. Its fibres are parametrized by `a -> (a,Y a^m,Z a^m)` away from the boundary and `s -> (0,sY,sZ)` on it, giving the stated elliptic quotients and connected fibres. The boundary has pullback mD, its projective-line class has square one, and the complement is C2 with the stated affine-coordinate inverse.

The cover equation `xi^m=s_D^m` factors into the m graphs `xi=zeta s_D`. The normalization map is `(x,zeta) -> (x,zeta s_D(x))`; projection is its inverse on each component. Thus the total normalization has m connected components. The existing correction and exact locators remain. A no-change finding row records why. No fresh PDF reading of unchanged Paper II pages 571–572 is awarded merely because their source was read.

The primary facsimile used was `https://scispace.com/pdf/logarithmic-transformations-on-elliptic-fiber-spaces-1uinrvp8jj.pdf`, DOI `10.1215/kjm/1250520560`. Its PDF bytes were not locally saved or hashed; no unavailable hash is asserted.

## Cross-paper directions

The common Paper II table row is:

> Torus-fibred threefolds with b1=b2=0: the Campana–Demailly–Peternell argument and the sign theorem for all degenerations. Uses: I, III, IV.

The exact directions recorded in the source are:

| Receiver | Supplier |
|---|---|
| II `cdp:st:D.1.13`, currently 5.12 | III `maps:src:B.5.2`, final 4.19 |
| II `ii:LR:covering`, final 39.1 | IV `night:P3F.47`, final 5.40 |
| III | II `push:src:E.5.2` and `push:src:E.5.3`, currently 30.1 and 30.4 |
| IV `iv:correction:P3K.36`, final 19.2 | data in II `night:P3K.36`, final 39.2 |

The first comparison uses the induced inverse homology maps under a biholomorphism and the distinct groups Z/2 and zero. The parameter-cover source comparison uses the explicit Weierstrass changes `t=27/(4 eta+27)`, `x=-t^2 X`, `y=i t^3 Y` and their inverses. These are checked directional uses. A claim about the absence of all circular proof dependencies would require a separate complete graph review and is not inferred from this table.

## Presentation, programs and actual image reading

The further-results list now has 308 distinct entries in increasing current statement-number order, with sentence-initial references capitalized. The two descriptions of Proposition 53.5 are joined into one entry. A float barrier keeps the dependency figure before this list. Parts are lettered A–G, and the final section is titled “Splitting of the comb cup-product kernel.” Six production uses of “owner” were replaced by mathematical statement references or the already identified mathematical object. The unrelated Fermat-cubic illustration was removed from the proof about the actual cubic.

All 159 inherited program paths were compared with the supplied repository-path list, current code files and records table; every SHA256 matched. Their historical run names are the actual repository paths and are retained. The one fresh calculation program has been added once to the Programs table and once to `records_II.tsv`, bringing that table to 160 rows. The path column is wider, uses seven-point monospaced text and permits breaks at slashes. The bibliography is ragged right and the Inoue class numeral is upright.

For the first corrected current PDF, all 119 changed pages were actually rendered and read with the image tool. The other 668 pages were pixel-identical to the supplied baseline; that comparison adds no fresh image-reading credit. The image pass found three additional problems: the stranded Proposition 4.3 heading, incorrect TOC anchors for Parts C/F, and one lowercase sentence-initial proposition reference. After their correction, all five changed pages of batch2 were actually image-read and accepted. The part entries now point to physical pages 302 and 674. Adding the new program changed six further pages; those six were read and exposed one orphan bibliography author line, whose layout correction was then built and verified by reading both changed pages774-775. The current batch4 source is b24298a99cd17fa01d6b76e34360224bef5893490b1ac7a6ee1cbfa8f0124a6f; current PDF is39abb3bba47a383f24cd1b646195b0b035d30598bee49a83a63d878e9f0e7b3b,787pages.

The image observations and actual build summaries are supporting evidence for the final reading report. They are separate from mathematical proof events. The 16 proposed check events specify their true type and prior proof exposure. They must be merged by root, which also owns the methodology count reconciliation and final cross-paper regeneration.

## Historical defect-page limits

The inherited defects table contains many old-page placeholders for checkpoint35/44 and other pre-final versions. Those historical PDFs have not been found among the supplied files. A source line or old text cannot determine the physical page of an unavailable historical PDF. The current paper's pages can be mapped to the current build, and the supplied 787-page baseline gives the pages for this continuation's old text. Historical old-page fields must explicitly identify unavailable PDFs rather than substitute the final paper's page number. Historical review statements remain historical; this continuation adds only its actual scoped review.

## Current reconciliation

All11,746 defect rows now have an explicit current printed location, surviving destination or no-printed-span explanation.10,507 historical old-PDF locations are explicitly unavailable;1,175 inherited physical-page records are retained as historical, and12 preamble rows have no printed page. The52 current-continuation rows identify their supplied baseline or earlier corrected-batch pages. The original source and review language are preserved; mechanical mapping does not award any new proof or image review. Both current and legacy batch4 builds pass on the same source; details are in the updated PaperII reading report.

## Scope-pass continuation after the reading corrections

Three exact D26 scope repairs have now been applied and built under both kernels: Wang’s sufficiently small nonzero scale, the smooth source and compact smooth curve used by the cup-product argument, and the nodal extension disc chosen after fixing its scalar. Their complete receiving proofs were compared with the relevant primary results; all three changed PDF pages (34, 36 and 69) were rendered and actually read. The current source is `4b819b589c24bbbf5263309adb9c5cb84f9d545a8b5c7d795f804d142d753431` and canonical PDF is `7945ef1521d52b22d341f693133cd282904c5fbdc9977ae2c9e6a4008a321c5a`, 787 pages. Both three-pass builds have no diagnostic and a maximum overfull line of 0.89041 pt. The cumulative continuation now has 55 exact defect/decision rows and 22 scoped event proposals. These supersede the counts in the earlier batch-4 paragraphs. The fresh image total is 119 distinct pages, with 135 page-readings. Whole-paper D26/D27 completion is still open; actual progress is in `scope_review_progress.md`.

Checkpoint 224 snapshot timing: root reports that its snapshot preceded promotion of scope batch 2. That checkpoint therefore contains the earlier clean batch-4 PDF alongside the newer source. The canonical workspace now contains the matching source/PDF pair stated above; the next checkpoint will carry the promoted PDF. This timing difference supplies no additional build or image-reading claim.


## Continuation 17: final matched source/PDF and completed targeted scope passes

Final source SHA256 `d7cecd58c966f1c919cf4218e07aaf45bc822b1a28cd9cceeed9f300cf8e8cfa`; canonical current-kernel PDF SHA256 `a61e648783c105d76ff745a2878e047c8d4d1af91c30e69dcf24383d9e09fd25`; matching legacy PDF SHA256 `6993b5bf98365ee4259a0a39a361c8d1452bdfb22ec9561174934cfeee38ce71`. Both kernels completed three successful passes, 787 pages, no diagnostic, one 0.89041 pt overfull line and none above 2 pt. The final source, aux, log, SyncTeX and PDF used for review were frozen in `scratch_checks/ii_review_final` before reading. The canonical PDF was promoted only after the actual final changed-page pass.

All 52 pages changed since the preceding scope3 PDF were rendered at 120 dpi, opened and read. No further visual defect was observed. Four additional actual views on the pre-count scope4 PDF are recorded separately and give no credit for its later changes. Across this continuation there are **192 actual page-readings on 150 distinct physical page numbers**. The unchanged pages retain their historical review records; image/glyph comparisons themselves add no fresh reading credit. The detailed final observations follow.

| Actual UTC reading | Final PDF pages | Observation |
|---|---|---|
| 2026-11-30T23:16:57.878293+00:00 | 2, 10, 11, 12, 13, 14 | Read full TOC first page, common table/dependency sentence, main A-G and first outline. Updated companion numbers have correct spacing; displayed formulas and tag margins readable; no clipping or collisions. |
| 2026-11-30T23:17:11.444423+00:00 | 15, 16, 17, 18, 19, 20 | Read outlines B-G, known/new table, full methodology including3483/2891 and1145/36/170/1864/263/5, organization, dependency figure and beginning of Further results. Counts match admitted selector; figure ends before list, no overlaps or clipped references. |
| 2026-11-30T23:17:29.203811+00:00 | 21, 22, 23, 24, 25, 26 | Read remaining Further results entries in final increasing order through61.1 and common marked conventions. Long list entries wrap within margins,53.5 appears once, and the common convention references I.3.2/I.12.8/I.6.6/I.7.8/I.8.1 have clean punctuation and spacing. |
| 2026-11-30T23:20:32.300311+00:00 | 40, 41, 160, 306, 307, 308 | 40–41: III.4.19 receiving references, displayed canonical/direct-image equations and full-page flow inspected. 160: revised connected Y and smooth compact connected curve B standing assumption read, Part B heading and normal-crossings statement fit. 306–308: I.B.2/I.3.2 references and matrix, exact-sequence, resonance formulas readable. |
| 2026-11-30T23:20:45.551378+00:00 | 323, 324, 325 | Read end of preceding proof and statements/proof opening of23.1–23.2. Coherent cohomology table, root-stack exact sequences, I.B.2/I.2.11/I.2.13 citations, two-parameter bounds, and displayed connection all fit with clean reference spacing. |
| 2026-11-30T23:20:54.589874+00:00 | 338, 341, 342 | Read section25 opening, fractional canonical pencil statement and proof, extended-fibration proof and its two finite peripheral matrices. Cross-paper I.B.2/I.15.7/I.9.4/I.9.5/I.18.3 references are readable with correct surrounding spacing; no collisions/clipping. |
| 2026-11-30T23:21:04.881314+00:00 | 346, 349, 352 | Read persistence statement25.6, Jacobian-extension proof page349, and circle-field statement26.4 with proof opening. I.15.7/I.9.5/I.B.2 references and parenthetical literature locators fit; equations, headings and footer spacing are clean. |
| 2026-11-30T23:21:13.717974+00:00 | 366, 367, 370 | Read section29 statement/proof pages, finite affine and integral collar comparisons, extension exact sequence, period-kernel and final exceptional-layer paragraphs. References I.9.4/I.9.5/I.B.2/I.6.6 and formula29.5 display cleanly; no layout defects observed. |
| 2026-11-30T23:21:25.764967+00:00 | 371, 378, 379 | Read full theorem29.3 page with normalization/finite-projection locators and comb proposition31.2 pages378–379. Boxed Hodge formulas, connection matrices, direct-image exact sequences, I.B.2/I.15.6/I.9.4/I.9.5/I.2.5 references and Grauert locator are cleanly displayed. |
| 2026-11-30T23:21:35.334026+00:00 | 386, 387, 388 | Read comb proof end, normalized Picard parameter definition and uniform non-torsion proof through its conclusion. Corrected real-and-imaginary-parts sentence visible on387. I.12.4/I.13.7/I.7.4 references and lattice equations32.2–32.7 fit cleanly. Section33 opens without crowding. |
| 2026-11-30T23:21:46.310300+00:00 | 394, 397, 398 | Read cusp-normalization restriction and boundary-cycle statement openings, then finite deck/lattice extension calculations. I.7.4/I.7.5/I.12.1/I.7.8/I.7.9/I.7.12/I.23.7 references fit; paired matrices, conjugacy formulas35.19–35.25 and wrapped tags are readable. |
| 2026-11-30T23:21:56.142589+00:00 | 400, 402, 404 | Read boundary lift/conjugacy page400, clutch winding/Cartan proof page402, and toric divisor statement/proof page404. I.7.8/I.16.4 references display cleanly; exact equations, boxed identity36.11, and degrees in36.7 remain within margins. |
| 2026-11-30T23:22:06.053471+00:00 | 406, 413, 419 | Read analytic descent and hexagonal intersection table, tangent-nonvanishing corollary38.2, and endpoint algebraic-reduction comparison. AC26 surname/locator display and I.7.12/I.7.5/I.12.1/I.7.2/IV.5.40 references are readable. The long inverse Weierstrass changes fit their line. |
| 2026-11-30T23:22:15.151080+00:00 | 422 | Read end of covering proof and remark39.2: u=r^4, w=r^2, u=w^2 and references IV.19.2/IV.17.6/IV.17.7 are correctly displayed; no clipping or spacing defect. |

The 27 reading findings P1–P23 and T1–T4 are settled in `code/c17_paper_ii/finding_dispositions.tsv`. P9/T2 closed after root's final shared-reference regeneration and this image pass. The canonical defects table has 11,753 rows, including 57 owned continuation defect/decision rows and two root-owned shared-reference/count rows. Every current page field identifies its final edited span, surviving destination or no-printed-span explanation. The 10,507 unavailable historical old-PDF entries remain explicitly unavailable. Current mechanical mapping supplies no new proof or image-reading credit.

D26: all 482 complete numbered statement environments and 51,754 characters of unnumbered prose outside statement/proof environments were read for parameter/scope/endpoint defects. The known/new table and conventions were reread, and all 308 Further results entries were read/sorted. Five scope corrections landed: Wang's small nonzero scale; smooth connected source and proper connected-fibre map to a smooth compact curve; the nodal disc chosen after fixing lambda; explicit surjectivity in Proposition12.3; and the smooth compact connected base curve in Definition13.1. Complete receiving proofs and the relevant primary passages were compared.

D27: the same whole-text statement/prose pass was supplemented by 67 complete local proof readings and three primary topology-proof comparisons. These identify actual maps, inverses, integral lattices, boundary data and invariants at the recorded uses. No further D27 correction was found in that scope. This is a targeted whole-text pass with selected full-proof comparisons; it does not assert a fresh independent reproof of every theorem or fresh reading of every unflagged proof paragraph.

All 93 continuation events occurred after printed-proof exposure and were merged by root with that exposure represented. Four initially mistyped targeted-check events were corrected to used/rechecked; separate fresh computation events retain their own type. The final displayed methodology counts are 3,483 associated entries in 2,891 recorded groups: 1,145 targeted proof checks, 36 independent re-proofs, 170 computation records, 1,864 used/rechecked records, 263 background records and five refutation records. These are aggregate historical/current counts, not 93 new independent proofs.

The detailed mathematical scope and event-by-event conclusions are in `code/c17_paper_ii/scope_review_progress.md` and `CHECK_EVENTS.tsv`. No new defect type beyond the registered D01–D27 was identified in this targeted pass.
