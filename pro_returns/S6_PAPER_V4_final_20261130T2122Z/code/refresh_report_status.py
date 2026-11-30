"""Keep the report's current status separate from its dated work history."""
from pathlib import Path
from datetime import datetime,timezone,timedelta
import csv,json,re
OUT=Path(__file__).resolve().parents[1]
counts=json.loads((OUT/'code/current_v_counts.json').read_text())
pages=json.loads((OUT/'code/v_page_admission.json').read_text())
with (OUT/'S6_PAPER_V4_progress.tsv').open() as f:progress=list(csv.DictReader(f,delimiter='\t'))
open_rows=[r for r in progress if r['status']!='done'];irows=[r for r in progress if r['category']=='Paper-I-result'];idone=sum(r['status']=='done' for r in irows)
now=datetime.now(timezone.utc).isoformat();vclosed=(OUT/'code/v_phase_admission.json').exists()
final_receipt_path=OUT/'code/final_overlay_admission.json'
final_admitted=final_receipt_path.exists() and not open_rows
admissions_path=OUT/'code/paper_i_admissions.json'
admissions=json.loads(admissions_path.read_text()) if admissions_path.exists() else []
with (OUT/'S6_PAPER_V4_findings_I_IV.tsv').open() as f:findings=list(csv.DictReader(f,delimiter='\t'))
reviews_path=OUT/'code/progress_reviews.json'
reviews=json.loads(reviews_path.read_text()) if reviews_path.exists() else []
if reviews:
    last=reviews[-1]
    review_status=(f"The latest actual scheduled movement review was {last['reviewed_utc']}, review{last['review_number']}. "
                   f"Its consecutive no-movement count is{last['consecutive_reviews_without_movement']}; "
                   f"its stopping-rule result is {last['stop_required_by_user_rule']}. "+
                   ("The completed task has no remaining scheduled movement review. " if final_admitted else
                    f"The next review is due {(datetime.fromisoformat(last['reviewed_utc'])+timedelta(hours=1)).isoformat()}. ")+
                   "This report refresh adds no movement review.")
else:
    review_status='The first scheduled movement review is due at about19:57UTC; no review is inferred from this status update.'
finding_table='\n'.join('| '+r['finding_id']+' | '+r['finding']+' | '+r['proposed_correction']+' '+r['effect_on_V']+' |' for r in findings)
excluded=[]
for folder in sorted((OUT/'agents').glob('paper_i_*/PI-*')):
    for name in ('workflow_exclusion.json','exposure_receipt.json'):
        if (folder/name).exists():
            excluded.append(str(folder.relative_to(OUT))+'/'+name)
block=f'''<!-- CURRENT_STATUS_BEGIN -->
## Current state — {now}

The Paper V mathematical application checks and PDF-image requirement are complete at the recorded scopes. {'The Paper V phase is admitted.' if vclosed else 'Final source-standard, defect-page and provenance-field admission remains in progress.'} Paper I has {len(admissions)}/84 additional checks admitted and {idone}/62 formerly underchecked results closed. The exact per-result recount and separate check queue determine this state. {'Every required row is closed and the final artifact admissions are recorded in code/final_overlay_admission.json.' if final_admitted else 'The task remains INCOMPLETE until every required row closes and the final artifact admissions are recorded.'}

The current V source is `{counts['source_sha256']}`. Its admitted current-kernel PDF is `{pages['pdf_sha256']}`,177 pages. The2024-11-01 and2026-11-01 kernel builds both have zero overfull boxes, zero missing fonts and zero undefined references/citations. The baseline v3 builds also had zero such defects. An intermediate178-page layout was repaired after actual page reading. All61 changed images and the full abstract-to-§1.6 opening are read:67 distinct required pages, no missing reading. See `S6_SERIES_PUBLISH_reading_V.md` and `code/v_page_admission.json`.

### Scope of the review and changes

The dependency census has48 rows:19 printed applications,11 hidden metadata associations, one replaced v3 attribution,10 requested upstream interfaces and7 series-table entries. Every row records its exact current supplier text, hash and receiving-use disposition. The two IV suppliers retain their checkpoint219 statement hashes. The current I/II/PAPERS.md/V common series table is retained; the precise III/IV discrepancy is delivered as a finding for the series owner's joint-table step. No claim is made that those five source tables already agree. Papers I–IV still match their authoritative attachment manifests (`code/readonly_source_verification.json`).

The refutation review records133 typed historical refutation events and1252 D25–D27 refinement rows, with their exact receiving-use dispositions. The report/ledger/decision cross-index and the additional outcome candidates are recorded separately; their administrative enumeration is not presented as an independent mathematical re-proof. The current IV trace/return chain, the K107 domain limitation, K91's unadmitted counterexample record, and the eight receiving supplier refinements are covered in `agents/v_refutations/refutation_review.md`, `mathematical_review.md` and `agents/v_dependencies/dependency_review.md`. No open source-paper question is silently declared repaired by a hidden-reference classification.

All D01–D27 types received the complete-source review through the combined exact line coverage. The current changed spans and final images received the further review recorded in the source and page-admission receipts. The admitted mathematical/presentation changes are:

| Change | Reason and settled result |
|---|---|
| Current cross-paper numbers and exact quotient-map citation | The over-base replacement and weighted target are supplied by I.16.7 and I.16.6. V now cites those exact maps for f_i=h_i e_i. |
| Finite-surface parity application | The degree-four covering matrix has image aα+bq with a+b even; its quotient pairing is [[0,1],[1,4]] in the specified ordered-real orientation. The inverse coordinates and complex-orientation sign are explicit. Pure q has the asserted non-descent. |
| Signed Picard/phase comparison | The signed permutation and inverse identify III's complex classes with V's classes; the exact phase map and global chain transport preserve the computed quadratic image [e(h−1),t]−12q(t). |
| Root-curve application | Identity root charts and cyclic groups send tautological root lines to O_X(S_j). Published I.2.5, I.12.2 and I.7.2 replace a repeated supplier computation while retaining the complete application and K_X=L^−6. |
| Specialization/homology proof ownership | New provisional lemma V4-001 owns the complete specialization and covering-cokernel argument. The full homology theorem owns the retained conclusion once; old02MP remains an alias of02MQ, and downstream references now name the appropriate owner. No permanent tag was created. |
| Primary citation scope | Two visible Hatcher citations and one metadata citation now name the PID extension on p196. Bierstone–Milman is pinned to the byte-verified arXiv v2 edition. All37 cited keys and their used locators were opened and reconciled. |
| Records and typography | The unused compendium macro is removed;44 program names are plain text; the full repository commit occurs once in §1.5; five Bézout and two Čech accents and one punctuation instance are corrected. Historical program paths/hashes remain in the records table. |
| Provenance | Actual model/mode/effort evidence, dates and recomputed association counts are stated. No numerical effort is invented for earlier sessions whose records omit it. The unsupported newly introduced source-availability sentence was removed. |
| Opening layout | The same six diagram nodes and edges are rearranged, three labels widened, and Further results spacing tightened. All five items fit on page10 and complex remains unbroken. |
| Table wording | Page68 names its Smith normal forms and cohomology ranks directly. No table entry or mathematical conclusion changes. |

The104 appended change-history rows preserve exact old/new text and reasons, including the unsuccessful heading-layout trial and its reversal. Enlarged original images disproved two initial visual readings: Proof. was already present on p136, and the p159 coefficient was already −D. Neither is a mathematical error or a surviving source repair. All exact page locations and superseded intermediate states are recorded in the continuing defects table.

### Additional Paper V strong checks

| Gate | Actual check scope | Result |
|---|---|---|
| VG01 | Finite-surface covering, integral pullback lattice and inverse, orientation and parity application | PASS; targeted scope only |
| VG02 | Root-chart/line morphism, direct images, canonical and coherent-cohomology application | PASS; targeted scope only |
| VG03 | Literal finite/cusp factorization, labelled framed product zero, inverse-image normal/boundary framing | PASS; asphericity/group/homology outside this scope |
| VG04 | Signed Picard/phase maps and inverse, new global chain transport, quadratic and coinvariant arithmetic | PASS; remaining connected-sum assertions outside this scope |
| VG05 | Complete new specialization/cokernel lemma V4-001, including exact finite image computation | PASS; independent re-proof |

Each checker saved its derivation and new program/output before target access. Root read every line, explicitly released the target, then read the full comparison and alternative computations before admitting the event. An earlier VG03 attempt exposed to an unsolicited search excerpt received no event; a fresh isolated instance completed the gate. Incidental unrelated post-freeze status output is disclosed in VG04's access log. No compilation, source reading or dependency-table operation is promoted to a strong check.

### Current V association totals

| Event type | Published-v3 retained scopes | Current retained scopes |
|---|---:|---:|
| Targeted proof checks |334|{counts['counts']['targeted proof check']}|
| Independent re-proofs |45|{counts['counts']['independent re-proof']}|
| Computations/formal certificates |166|{counts['counts']['computation or formal certificate']}|
| Used and rechecked |340|{counts['counts']['used and rechecked in this run']}|
| Background without fault found |86|{counts['counts']['carried as background without fault found']}|

These are statement-event associations, not claims that every whole theorem was independently proved that many times. Consolidated aliases retain one event per event_id. The120 statement environments retain127 identifiers;1003 current body associations are selected. Introductory outline scopes remain separately8 targeted and3 independent. The complete per-statement events, uses, used-by lists and back-links are regenerated in `S6_SERIES_PUBLISH_checks_V.md`.

### References opened and evidence

`S6_PAPER_V4_primary_review.md`, `agents/v_text_review/PRIMARY_REMAINING_REVIEW.md`, `ALL_PRIMARY_COVERAGE.md` and the47-row receipt table give every exact primary locus, source address and available byte/response hash. The bibliography has37 keys,99 visible uses and34 metadata uses. Cached primary-text receipts and supplied text extracts are distinguished from downloaded PDF hashes. The bounded literature search recovers V's existing versions and does not establish a universal novelty theorem. Records-page, full-commit and CC0 addresses were opened; no claim is made that this new overlay is already present at the historical commit.

The subsequent Paper I work records its additional primary-source openings in each frozen access log and source receipt. `code/paper_i_arithmetic_primary_receipts.json` identifies the exact Schuett, Bertolini–Darmon–Prasanna, Duke–Imamoglu and Eichler–Zagier editions by address and PDF hash; each checker records the actual theorem and pages used. `code/cm_curve_primary_receipts.json` gives the exact Cremona curve records and their original data-file hashes. The late IA08/000Z receipts and `code/final_arithmetic_primary_review.json` additionally identify Stein's finite modular-form comparison loci and Sutherland's arbitrary-order class-polynomial theorem. The individual packages also record the Fujimoto, Buchdahl, Abramovich–Karu–Matsuki–Wlodarczyk and Cartan loci and the attached Abasheva–Deev input. These readings support the stated applications at their recorded scopes. Raw primary papers and their text extractions remain outside the returned archive.

### Paper I checks and findings for the series owner

All239 supplied result identities agree with the checkpoint219 inventory-alias recount. The starting deficit was84 checks across62 identities:11 had zero and51 had two. The current deficit is{84-len(admissions)}. Every added event records its exact current statement, method, independent frozen artifacts, explicit root release, complete comparison and root admission. `S6_PAPER_V4_paper_I_checks.md` gives every target and method; the queue and counts include only admitted events. Current remark owners and retained aliases remain explicit under D-V4-009.

There are{len(excluded)} excluded Paper I attempts, each receiving no check event. The exact exposure or incomplete-freeze record is preserved at: {'; '.join(excluded)}. Their replacement assignments are in `code/paper_i_reassignments.json`; replacements have their own separate derivations and admission records. Completed diagnostic work on an excluded attempt does not restore its eligibility.

| Finding | Exact issue | Correction and receiving use in V |
|---|---|---|
{finding_table}

The findings deliver corrections to the series owner. This run changes no text of Papers I–IV. A proved target with an implicit citation, missing explanation or exact convention receives its actual targeted-check event; no mathematical refutation is inferred solely from that explanatory finding. The scope counterexample for0318 is retained with its precise candidate and line-bundle maps. The literal positive-loop claim in030M has a separate refutation event: the computed map is j to j−1, so0 maps to11. Its correction, exact marking and check of every possible receiving use in V are recorded in `code/paper_i_cusp_sign_finding_receipt.json`; that refutation event adds no strong-check credit.

Current granular progress: {len(open_rows)} rows not yet done. {review_status}
<!-- CURRENT_STATUS_END -->
'''
p=OUT/'S6_PAPER_V4_report.md';text=p.read_text()
text=re.sub(r'\A(?:INCOMPLETE|COMPLETE)\b','COMPLETE' if final_admitted else 'INCOMPLETE',text,count=1)
if '<!-- CURRENT_STATUS_BEGIN -->' in text:text=re.sub(r'<!-- CURRENT_STATUS_BEGIN -->.*?<!-- CURRENT_STATUS_END -->\n',lambda m:block,text,flags=re.S)
else:
 marker='## Input verification';assert marker in text;text=text.replace(marker,block+'\n'+marker,1)
text=text.replace('## Paper I\n\nThe counts have been independently recomputed','## Initial Paper I state\n\nThe counts have been independently recomputed')
text=text.replace('## Build and reading\n\nThe version 3 baseline','## Initial build and reading state\n\nThe version 3 baseline')
p.write_text(text,newline='\n');print(json.dumps({'utc':now,'V_phase_admitted':vclosed,'Paper_I_checks_admitted':len(admissions),'Paper_I_results_closed':idone,'findings':len(findings),'excluded_attempts':len(excluded),'open_rows':len(open_rows),'review_status':review_status},indent=2))
