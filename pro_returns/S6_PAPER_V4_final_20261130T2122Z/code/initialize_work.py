from pathlib import Path
import csv, hashlib, json, shutil
from datetime import datetime, timezone, timedelta

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'S6_PAPER_V4'
BASE=ROOT/'sources'
SERIES=BASE/'S6_SERIES_PUBLISH_checkpoint_117'
NOW=datetime.now(timezone.utc).isoformat()
receipt=json.loads((OUT/'code/restore_inputs_receipt.json').read_text())
START=receipt['start_utc']

def write(name, text):
    p=OUT/name
    if p.exists(): raise RuntimeError(f'Refusing to overwrite {p}')
    p.write_text(text,encoding='utf-8',newline='\n')

def table(name, fields): write(name,'\t'.join(fields)+'\n')

for n in ['S6_SERIES_PUBLISH_defects_V.tsv','S6_SERIES_PUBLISH_checks_V.md']:
    shutil.copyfile(SERIES/n,OUT/n)
shutil.copyfile(BASE/'S6_series_V_public_v3.tex',OUT/'S6_SERIES_PUBLISH_V.tex')
(OUT/'papers').mkdir(exist_ok=True)
sources={'I':BASE/'S6_series_I_public_v1.tex','II':SERIES/'S6_SERIES_PUBLISH_II.tex','III':SERIES/'S6_SERIES_PUBLISH_III.tex','IV':SERIES/'S6_SERIES_PUBLISH_IV.tex','V':OUT/'S6_SERIES_PUBLISH_V.tex'}
for p,s in sources.items():
    (OUT/'papers'/f'{p}.tex').symlink_to(s.resolve())
(OUT/'papers/PAPERS.md').symlink_to((ROOT/'inputs/PAPERS.md').resolve())

with (SERIES/'CHECK_EVENTS.tsv').open(newline='') as f: fields=next(csv.reader(f,delimiter='\t'))
table('CHECK_EVENTS.tsv',fields)
table('S6_PAPER_V4_findings_I_IV.tsv',['finding_id','paper','statement','tag','finding','evidence','proposed_correction','effect_on_V','status'])
table('S6_PAPER_V4_new_tags.tsv',['provisional_tag','label','kind','statement','reason','status'])
table('S6_SERIES_PUBLISH_records_V.tsv',['printed_path','repository_path','sha256','status','evidence'])
table('S6_PAPER_V4_provenance_checks.tsv',['claim_id','location','claim','against_records','by_recomputation','against_primary_source','status','evidence'])
with (SERIES/'S6_DEFECT_REGISTER.csv').open(newline='') as f: fields=next(csv.reader(f))
write('S6_PAPER_V4_register_additions.csv',','.join(fields)+'\n')
write('S6_PAPER_V4_report.md',f'''INCOMPLETE

# Paper V version 4 and Paper I additional checks

Run S6_PAPER_V4 began on 30 November 2026. The first program-recorded UTC start is {START}; the attachment intake immediately preceded it. Model: GPT-6 Astra (OpenAI), ChatGPT Pro mode; the inherited effort has no separately exposed numeric setting.

## Input verification

The original base manifest verified 19,023 files with zero mismatches before applying the checkpoint overlay. Checkpoint 219 verified 22,999 rows with zero mismatches after the overlay. The exact archive hashes and execution record are in `code/restore_inputs_receipt.json`. Papers I–IV remain read-only source inputs. Paper V begins byte-for-byte from the published version 3 source.

## Current work

Dependency mapping, the refutation census and defect review are in progress in three parallel review lanes. No completed proof, clean-build, page-reading or three-check gate is asserted by restoration or inventory work.

## Changes and errors

No source change has yet been admitted. Each later change is recorded in the defects table and described here at its actual scope.

## Paper I

The supplied counts will be independently recomputed from checkpoint 219 before any additional checks are awarded.

## Build and reading

The version 3 baseline and version 4 builds, log checks and actual rendered-page readings remain open.
''')
write('PROGRESS_LEDGER.md',f'''# S6_PAPER_V4 progress ledger

## Run opened — {START}

Main question: complete Paper V version 4 against the supplied checkpoint 219, then give every current Paper I result three recorded strong checks. Initial gate: verified source restoration; no mathematical closure is inferred from file verification.

The row table `S6_PAPER_V4_progress.tsv` records individual open and closed obligations. Dependency, refutation and page rows will be expanded as their exact enumeration is established. A criterion closes independently when its own evidence is complete. No packaging operation counts as mathematical progress.

Checkpoint 01 is due 45 minutes after the recorded start: {(datetime.fromisoformat(START)+timedelta(minutes=45)).isoformat()}. The first progress review is due after three hours; subsequent reviews are hourly. No stalled review is recorded at start.
''')
write('OPEN_DECISIONS.md',f'''# Decisions

## D-V4-001 — manifest order — {NOW}

The restoration instruction describes a base check after overlaying checkpoint 219. The base manifest describes the original base bytes, some of which the overlay replaces. We verified the original base first, then overlaid checkpoint 219 and verified every overlay row. This proves both requested source identities without treating authorized replacements as corruption. Sources are read-only after restoration.

## D-V4-002 — source scope — {NOW}

Only the supplied attachments supply prior work. No Library, Space, project or previous-conversation search is performed. Saving newly produced deliverables does not introduce an outside source.

## D-V4-003 — honest event scope — {NOW}

Use reviews and text comparisons receive their actual event types. Additional strong proof checks require a saved derivation read by the root before the checker receives the printed target proof. No count is increased for restoration, keyword search, compilation or table generation.

## D-V4-004 — provenance names and dates — {NOW}

The requested model name for this work is GPT-6 Astra (OpenAI), ChatGPT Pro mode. No numeric effort is supplied by the runtime; records state that fact. The run name and dates belong in external provenance records; the paper's methodology states model, mode, dates and work in ordinary prose, following the explicit section 1.5 requirement.
''')
write('S6_SERIES_PUBLISH_reading_V.md','# Paper V rendered-page reading\n\nNo page-reading credit has yet been recorded. Baseline and revised images will be compared and each changed page read.\n')
write('S6_PAPER_V4_paper_I_checks.md','# Additional checks of Paper I\n\nThe checkpoint 219 count verification is pending. No additional strong check has yet been awarded.\n')
write('S6_PAPER_V4_deposit_fields_V.md','# Paper V version 4 deposit fields\n\nPending final text, verified counts and provenance checks. This file is not ready for deposit.\n')
write('MERGE.md','''# Merge instructions

This working package is an overlay of the series directory. Papers I–IV are never replaced by it.

| File | Action |
|---|---|
| S6_SERIES_PUBLISH_V.tex and PDF | Replace Paper V only after the final status is complete and all listed gates close. |
| S6_SERIES_PUBLISH_defects_V.tsv, checks_V.md, records_V.tsv, reading_V.md | Replace their Paper V counterparts; existing histories are retained. |
| S6_PAPER_V4_dependencies.tsv | Merge use rows by the V occurrence identity; regenerate cross-paper references and compare IV statement hashes with the later IV source. |
| S6_PAPER_V4_findings_I_IV.tsv | Apply each admitted finding in the owning series paper; no I–IV source is included here. |
| S6_PAPER_V4_new_tags.tsv | Assign permanent tags to provisional V4 tags; preserve existing tags. |
| S6_PAPER_V4_register_additions.csv | Merge new defect types and check the other papers for them. |
| CHECK_EVENTS.tsv | Append this run's events only, deduplicating by event_id. Never replace the series event history. |
| S6_PAPER_V4_paper_I_checks.md | Incorporate the additional gated-check derivations and comparisons with their actual outcomes. |
| S6_PAPER_V4_provenance_checks.tsv | Merge provenance evidence and recompute from the final combined event table. |
| Other S6_PAPER_V4 tables, report, ledger, decisions, code and agent work | Retain as this run's evidence. |

The reading-only `papers/` directory, attached sources, external literature and temporary page images are excluded from every returned ZIP.
''')
obligations=[('restore','input-manifests','done','code/restore_inputs_receipt.json'),('dependency','all-uses-enumerated','open',''),('refutation','all-refutations-enumerated','open','')]
for r in csv.DictReader((SERIES/'S6_DEFECT_REGISTER.csv').open()): obligations.append(('defect',r['type_id'],'open',''))
for n in ['references','series-table','notation','links','sections-standard','baseline-build','pdfLaTeX-build','current-kernel-build','changed-pages-reading','front-matter-reading','deposit-fields','provenance-three-way','Paper-I-count-verification','Paper-I-three-checks']:
    obligations.append(('gate',n,'open',''))
with (OUT/'S6_PAPER_V4_progress.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['category','id','status','evidence','updated_utc'])
    w.writerows([(*x,NOW) for x in obligations])
print('Initialized overlay, record files and',len(obligations),'initial obligations at',NOW)
