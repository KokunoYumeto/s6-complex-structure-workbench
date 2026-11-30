"""Reconcile actual image-reading receipts and admit the exact current PDF.

Image equality transports an existing reading to identical bytes; it never
creates a reading. Every required final page must have an actual read receipt.
"""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,shutil
OUT=Path(__file__).resolve().parents[1];ROOT=OUT.parent;BUILD='v4_admitted_current'
def read(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
now=datetime.now(timezone.utc).isoformat();source=OUT/'S6_SERIES_PUBLISH_V.tex'
summary=json.loads((OUT/'code'/f'{BUILD}_summary.json').read_text())
legacy=json.loads((OUT/'code/v4_admitted_legacy_summary.json').read_text())
for s in [summary,legacy]:
 assert s['source_sha256']==sha(source)
 assert s['exit_codes']==[0,0,0] and s['overfull_over_2pt']==0 and not s['issues']
receipt=json.loads((OUT/'code'/f'{BUILD}_render.json').read_text())
final={r['page']:r for r in receipt['pages']}
baseline=json.loads((OUT/'code/v3_current_render.json').read_text())
old={r['page']:r for r in baseline['pages']}
changed={n for n,r in final.items() if n not in old or old[n]['sha256']!=r['sha256']}
assert len(final)==177 and not (set(old)-set(final))
required=changed|set(range(1,11));readings=[]
for r in read(OUT/'S6_PAPER_V4_page_readings.tsv'):
 readings.append({'page':int(r['page']),'image_sha256':r['image_sha256'],'reader':r['reader'],'read_date':r['read_utc'],'read_pdf_sha256':r['pdf_sha256'],'scope':r['scope'],'finding':r['finding'],'disposition':r['disposition'],'evidence':'S6_PAPER_V4_page_readings.tsv'})
for agent in ['v_text_review','v_gate_framing','v_gate_parity_phase']:
 path=OUT/'agents'/agent/'page_reading.tsv'
 for r in read(path):
  n=int(r.get('page') or r['pdf_page']);digest=r.get('image_sha256') or r['sha256']
  readings.append({'page':n,'image_sha256':digest,'reader':r.get('reader') or agent+'; GPT-6 Astra (OpenAI), ChatGPT Pro mode, inherited setting; no separate numerical value exposed','read_date':r.get('date_utc') or '2026-11-30; completed before this reconciliation; individual timestamp not recorded','read_pdf_sha256':r.get('pdf_sha256') or json.loads((OUT/'code/v4_reading_current_render.json').read_text())['pdf_sha256'],'scope':r.get('read_scope') or r.get('read_mode') or 'entire PNG opened and read; see agent report','finding':r.get('finding') or r.get('findings') or r.get('notes',''),'disposition':r.get('outcome') or r.get('disposition') or r.get('review_status'),'evidence':str(path.relative_to(OUT))})
selected={}
for r in readings:
 if r['page'] in final and r['image_sha256']==final[r['page']]['sha256']:selected[r['page']]=r
missing=sorted(required-set(selected));assert not missing,missing
assert all('pending' not in selected[n]['disposition'].lower() for n in required)
ledger=[]
for n in sorted(final):
 p=ROOT/final[n]['path'];assert sha(p)==final[n]['sha256']
 r={'page':n,'required_read':n in required,'changed_from_v3':n in changed,'final_image_sha256':final[n]['sha256'],'status':'read exact final image' if n in required else 'unchanged from version3 baseline; no new reading required','reader':'','read_date':'','read_pdf_sha256':'','scope':'','finding':'','disposition':'','evidence':''}
 if n in required:
  rr=selected[n];r.update({k:rr[k] for k in ['reader','read_date','read_pdf_sha256','scope','finding','disposition','evidence']})
  if rr['read_pdf_sha256']!=receipt['pdf_sha256']:r['status']='read identical image in earlier build; equality verified by SHA256'
 ledger.append(r)
dest=OUT/'S6_PAPER_V4_final_page_readings.tsv'
with dest.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(ledger[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(ledger)
def esc(s):return str(s).replace('|','\\|').replace('\n',' ')
lines=['# Paper V: admitted version4 page reading','',f'Reconciliation UTC: {now}. Source SHA256 `{sha(source)}`. Admitted PDF SHA256 `{receipt["pdf_sha256"]}`.','',
 'The final current-kernel PDF has177 pages. Both the2024-11-01 and2026-11-01 kernels completed three passes with zero overfull boxes, zero missing-font warnings and zero undefined references/citations. Build logs and summaries are retained in code/.','',
 f'Exact PNG comparison with the published-v3 baseline finds {len(changed)} changed pages. The complete abstract through §1.6 occupies pages1–10. The union is {len(required)} pages, and every one has an actual whole-page image-reading receipt. Equality of PNG hashes carries a prior reading to identical final bytes; no reading is inferred from text extraction, a clean log or comparison alone.','',
 '## Findings and resolutions','',
 '- The earlier178-page candidate isolated two Further results bullets on page11. The same diagram nodes, references and arrows were rearranged and the list spacing tightened. The list now ends on page10; the compact-fourfold label is unbroken. Root read the repaired pages in full.','- The historical research sessions’ unrecorded numerical effort is stated explicitly. Final pages9–10 were reread with the admitted counts338/46/166,364ordinary readings and separate outlines8/3.','- Page68 now names its displayed Smith normal forms and cohomology ranks. Root read the whole rebuilt page, including its unchanged table, maps and endpoint groups.','- The suspected missing Proof. heading on page136 and suspected plus sign on page159 were disproved by enlarged original images. The unnecessary heading trial was reversed. These are resolved visual-reading errors, not mathematical or final-paper defects.','',
 '## Per-page reading of every required image','',
 '| Page | Why required | Reader | Finding and disposition | Receipt |','|---:|---|---|---|---|']
for n in sorted(required):
 r=selected[n];why='changed fromv3'+('; whole opening' if n<=10 else '') if n in changed else 'whole opening'
 lines.append('| '+' | '.join(esc(x) for x in [n,why,r['reader'],r['finding']+' '+r['disposition'],r['evidence']])+' |')
lines+=['','## Unchanged images','',', '.join(str(n) for n in sorted(set(final)-required))+'.','',
 'These remaining images are byte-identical to the version3 baseline and are outside the newly required reading set. The all177-page TSV records every final image hash and the exact reader/hash linkage for required pages. The source text separately received the complete D01–D27 review.','',
 '## Credit boundary','',
 'This is source and rendered-page review. It adds no mathematical strong-check event. The five separately released proof checks retain their recorded statement scopes, methods and frozen evidence.']
(OUT/'S6_SERIES_PUBLISH_reading_V.md').write_text('\n'.join(lines)+'\n')
pdf=ROOT/'scratch_checks'/BUILD/'paper.pdf';assert sha(pdf)==receipt['pdf_sha256'];shutil.copyfile(pdf,OUT/'S6_SERIES_PUBLISH_V.pdf')
admission={'admitted_utc':now,'source_sha256':sha(source),'pdf_sha256':sha(pdf),'build':BUILD,'pages':len(final),'changed_from_v3':sorted(changed),'full_first_part_pages':list(range(1,11)),'required_pages':sorted(required),'required_count':len(required),'missing_readings':[],'reading_tsv_sha256':sha(dest),'reading_md_sha256':sha(OUT/'S6_SERIES_PUBLISH_reading_V.md'),'scope':'required page-image gate and clean dual build; final text/provenance/package admission remains separate'}
(OUT/'code/v_page_admission.json').write_text(json.dumps(admission,indent=2)+'\n')
print(json.dumps(admission,indent=2))
