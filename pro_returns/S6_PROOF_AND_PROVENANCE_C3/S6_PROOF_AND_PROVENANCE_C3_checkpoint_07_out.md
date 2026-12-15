# S6_PROOF_AND_PROVENANCE_C3 — checkpoint 07

Ordinary checkpoint scheduled for 14 December 2026 at 19:57:30 UTC (20:57:30 Berlin). Public model credit: **GPT-6 Astra (OpenAI), ChatGPT Pro mode**. Work continues after this checkpoint.

## What the reader gains since checkpoint 06

Paper II now gives direct routes between its six main theorems and their outlines. The existing **Mechanism.** word under each theorem links forward to the corresponding outline; the existing outline heading returns to the theorem. For example, the exact source change is:

```tex
% Before
\textit{Mechanism.} The conormal filtration includes the torsion
% After
\hyperlink{outline-II-A}{\textit{Mechanism.}} The conormal filtration includes the torsion
```

The corresponding return changes `\subsubsection*{Theorem A}` to `\subsubsection*{\hyperref[series:II:A]{Theorem A}}`. The same pairing applies to B–F. These twelve wrappers retain the existing mathematical sentences. The backmatter bookmark now says “Source notes, programs and references,” matching its actual first destination. The exact edits are in `review/II/C3_navigation/ROUTE_EDITS.json`.

Twenty-three destinations that previously landed on the page before their visible heading now land with that heading. Twenty-two local guards use `\Needspace{5\baselineskip}`; the part heading for “Periods, tangent cohomology and deformations” uses ten baselines. The final navigation reader checked the repaired destinations against the actual heading pages. This is a local placement correction; it does not replace a statement or proof. The changes and final checks are in `C3_navigation/ANCHOR_GUARD_EDITS.json` and `C3_navigation/build07/FINAL_ACCEPTANCE.json` under Paper II’s review directory.

Four bibliography boundaries now carry explicit interword spacing before their DOI. The bounded replacement is `\newblock \doi{` → `\newblock\ \doi{`. It fixes visible collisions in the Catanese 1984 and Huybrechts entries on pages 845 and 853. Mond–Pellikaan and Saint-Donat had the same source boundary, although their DOIs already began on a new line. All four complete entries were read back, and their final rendered pages were inspected. A reported Schütt–Shioda collision was rejected after independent inspection showed an existing space; that entry was preserved. Metadata, page ranges, identifiers and locator qualifications were retained.

## Paper II acceptance and this release

Paper II’s exact release acceptance was bound at **19:50:23 UTC**, with verification passing over **47 bound artifacts and 549 coverage rows**. This accepted edition is being released inside ordinary checkpoint 07. The archive saves are still to be recorded after packaging and verification; this note does not report a save before it happens. Paper I remains the accepted 438-page checkpoint 03 edition. Papers III–V remain unopened for their new C3 edits; Paper III is next after this checkpoint releases Paper II.

The accepted Paper II reader has **865 pages**. Its final visual join covers every page through **26 actual views of the final build and 839 carries from earlier actual readings**, each justified by complete raw-RGB identity at the same dimensions and rendering settings. Original readers, dates, findings and scopes stay attached. Rendering, hash agreement and compilation do not create a new proof reading or a new image-view claim.

The exact manuscript reconciliation covers **505 current formal environments and 451 proofs**, with 44 aliases. It preserves and joins all **487 original statements, 447 original proofs, 161 original credit objects and 71 original insertions**. The 42 different-reader opening source-role decisions are appended to the provenance ledger; its 687 preceding rows remain byte-identical, giving 729 rows. The final PROOFREAD section table includes a transparent correction to seven tag-to-section mappings. That record correction does not change the manuscript or reset historical readings.

## Earlier C3 work retained, with its original scope

The comparison also identifies the original C2 input, the C2 parent resume source, and the matching checkpoint 08 `live_after_snapshot` source separately. Only the required Paper II members were streamed from those archives; no full archive was extracted. Their exact identities and the current comparison are in `review/C3/checkpoint07/MANUSCRIPT_CHANGE_SUMMARY.json`.

The broader Paper II C3 pass includes the local/global source-credit distinction around 01BZ, the explicit real Schur-complement proof work for 01EK, and the independently challenged IIA3 minima result. IIA3 gives attained Hodge minima on the stated open families for every number of teeth at least twelve; the precise splitting problem for arbitrary tooth counts and special loci retains its stated limits. These improvements predate checkpoint 06. They are not being counted again as new work in the present interval.

For this interval, `II_since_checkpoint06.patch` contains 40 bounded change groups: twelve link wrappers, one bookmark label, twenty-three local guards and four spacing boundaries. Their exact inverse recovers the entire archived checkpoint 06 source. No mathematical statement, proof, mechanism sentence or source-credit wording changed in this cycle.

## Bibliography and navigation evidence

All **252 bibliography entries** reconcile to the current source. The **44 changed complete entries** have actual readbacks; unchanged entries retain the original complete-reading date. An independent reversal of all 49 bounded metadata/display operations recovers the original whole bibliography and all 252 original entry hashes. The 2,164 citation occurrences use 223 distinct keys, with no unresolved entry identity. Version and pagination distinctions remain explicit, including Huybrechts’ draft locators, Serre’s editions and Demailly’s chapter pagination. The Łojasiewicz place decision retains its catalogue-record qualification and the conflicting record; it is not presented as title-page inspection.

All 252 bibliography destinations match the current entries. All 3,456 printed author/year link fragments and all 3,462 citation annotation destinations pass their checks. Six extra rectangles arise where two author links cross page turns: two cover footer numerals and four contain no glyphs, including two empty edge rectangles. Their destinations are correct. These artifacts are recorded explicitly, without claiming that every annotation contains a citation label or lies wholly inside the page. External website reachability and fresh whole-source mathematical reading are outside this acceptance.

## References for the works named in this note

- Fabrizio Catanese, “Commutative algebra methods and equations of regular surfaces,” in L. Bădescu and D. Popescu (eds.), *Algebraic Geometry: Proceedings of the International Conference held in Bucharest, Romania, August 2–7, 1982*, Lecture Notes in Mathematics 1056, Springer, Berlin–Heidelberg, 1984, pp. 68–111. DOI: [10.1007/BFb0071770](https://doi.org/10.1007/BFb0071770).
- Jean-Pierre Demailly, “\(L^2\) Hodge theory and vanishing theorems,” in J. Bertin, J.-P. Demailly, L. Illusie and C. Peters, *Introduction to Hodge Theory*, SMF/AMS Texts and Monographs 8, American Mathematical Society, Providence, RI, and Société Mathématique de France, Paris, 2002; English translation by James Lewis. The [author’s chapter](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/hodge-ams.pdf) has its own pp. 1–95, which supply the cited pagination.
- Daniel Huybrechts, *Lectures on K3 Surfaces*, Cambridge Studies in Advanced Mathematics 158, Cambridge University Press, Cambridge, first edition, 2016. DOI: [10.1017/CBO9781316594193](https://doi.org/10.1017/CBO9781316594193). The paper’s locators refer to the [449-page author draft](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf), copyright 2015.
- Stanisław Łojasiewicz, *Ensembles semi-analytiques*, IHÉS, Bures-sur-Yvette, 1965; also typeset by Michel Coste. [Catalogue record](https://ci.nii.ac.jp/ncid/BA79956320). The accepted imprint is based on the separately recorded Harvard holding; this NII record’s differing place is explicitly disclosed in the metadata evidence.
- D. Mond and R. Pellikaan, “Fitting ideals and multiple points of analytic mappings,” in E. Ramírez de Arellano (ed.), *Algebraic Geometry and Complex Analysis: Proceedings of the Workshop held in Pátzcuaro, Michoacán, Mexico, August 10–14, 1987*, Lecture Notes in Mathematics 1414, Springer, Berlin–Heidelberg, 1989, pp. 107–161. DOI: [10.1007/BFb0090254](https://doi.org/10.1007/BFb0090254).
- B. Saint-Donat, “Techniques de descente cohomologique,” in *Théorie des topos et cohomologie étale des schémas*, SGA 4, tome 2, exposé V bis, Lecture Notes in Mathematics 270, Springer, Berlin–Heidelberg, 1972, pp. 83–162. DOI: [10.1007/BFb0061321](https://doi.org/10.1007/BFb0061321). The [re-typeset edition](https://www.normalesup.org/~forgogozo/SGA4/tomes/tome2.pdf), version 71766d9 of 30 July 2024, gives the relevant material on pp. 90–92 with original pp. 140–142 marked in the margin.
- Matthias Schütt and Tetsuji Shioda, “Elliptic surfaces,” in J. Keum, S. Kondō, K. Konno and K. Oguiso (eds.), *Algebraic Geometry in East Asia—Seoul 2008*, Advanced Studies in Pure Mathematics 60, Mathematical Society of Japan, Tokyo, 2010, pp. 51–160. DOI: [10.2969/aspm/06010051](https://doi.org/10.2969/aspm/06010051). The paper’s section and page locators use [arXiv:0907.0298v3](https://arxiv.org/pdf/0907.0298v3), 9 July 2010.
- Jean-Pierre Serre, *Algèbre locale. Multiplicités*, Lecture Notes in Mathematics 11, second edition, notes by Pierre Gabriel, Springer, Berlin–Heidelberg–New York, 1965. The cited chapter pagination is from this edition; DOI [10.1007/978-3-540-37123-6](https://doi.org/10.1007/978-3-540-37123-6) identifies the third edition of 1975, second corrected printing 1997, with continuous pagination.

## Continuity and package metadata

Progress review 03 records **movement false; consecutive reviews without qualifying movement: 1**. This interval’s substantial production work is recorded without reclassifying it as new mathematical progress. The latest review inbox check was empty. The checkpoint-boundary preparation recheck at19:56UTC was also empty, with no next page token; no new C3 message was received. The next review remains 20:42:30 UTC; the next ordinary checkpoint is 20:42:30 UTC. Work proceeds with Paper III after this release.

The package retains editable paper trees, current matching readers and useful provenance/acceptance records. Downloaded scans, rendered page images, caches, superseded builds and nested archives are excluded. The archive’s contents and both saves will be verified by the root before their receipts are reported.

No additional mathematical statement was proved or refuted since checkpoint06, and no new source error was found during this production interval. No additional material is needed to begin PaperIII; the complete supplied manuscript and its inherited evidence are present. The earlier C2 packaging, ordered-release and bibliography messages remain applied; no new C3 inbox message has been received at the latest completed check.

**ZIP size:** `{{ZIP_SIZE_BYTES}}` bytes. **ZIP SHA-256:** `{{ZIP_SHA256}}`. **Verified save time:** `{{CHECKPOINT_SAVE_UTC}}`.

These fields are provisional until the archive is created. A note inside an archive cannot contain that same archive’s final self-hash. The archived copy therefore retains this explanation; the separately delivered outgoing note receives the final size, hash and verified save metadata after packaging.
