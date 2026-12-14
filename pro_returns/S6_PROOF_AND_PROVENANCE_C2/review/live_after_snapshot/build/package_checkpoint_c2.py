#!/usr/bin/env python3
"""Package a frozen matching reader set plus separately identified live evidence.
The output is streamed into chunks no larger than 95 MiB; source books are excluded.
"""
from pathlib import Path
import argparse,shutil,hashlib,csv,json,datetime,zipfile,io
p=argparse.ArgumentParser();p.add_argument('--snapshot',required=True);p.add_argument('--live',required=True);p.add_argument('--baseline',required=True);p.add_argument('--number',required=True);p.add_argument('--out',required=True);p.add_argument('--allow-pending-build',action='store_true');a=p.parse_args()
snap=Path(a.snapshot).resolve();live=Path(a.live).resolve();base=Path(a.baseline).resolve();out=Path(a.out).resolve();out.mkdir(parents=True,exist_ok=True)
name=f'S6_PROOF_AND_PROVENANCE_C2_checkpoint_{a.number}'
stage=out/(name+'_stage');stage.mkdir(exist_ok=False)
def cp(src,dst):
 dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dst)
# Latest private records and replay scripts are own work, distinct from reader sources.
for sub in ['review','records']:
 shutil.copytree(live/sub,stage/sub,symlinks=False,
                 ignore=shutil.ignore_patterns('vendor','__pycache__','*.pyc'))
# C2 uses a fresh numbering sequence. The parent already holds all inherited
# PDF/image bytes; retain their exact identities rather than treating parent
# checkpoint13 images as current C2 checkpoint01 evidence.
inherited_binaries=[]
for f in (stage/'review').rglob('*'):
 if f.is_file() and f.suffix.lower() in {'.pdf','.png','.jpg','.jpeg','.webp'}:
  rel=f.relative_to(stage);old=base/rel
  if old.is_file() and hashlib.file_digest(f.open('rb'),'sha256').hexdigest()==hashlib.file_digest(old.open('rb'),'sha256').hexdigest():
   inherited_binaries.append({'path':str(rel),'bytes':f.stat().st_size,'sha256':hashlib.file_digest(f.open('rb'),'sha256').hexdigest(),'archive':'S6_PROOF_AND_PROVENANCE_checkpoint_13.zip','archive_sha256':'64e5974a3e3eb493db90641a342a0359ae315f2f7e90503171fbd9a69778941a'})
   f.unlink()
(stage/'review/C2_INHERITED_BINARY_REFERENCES.json').write_text(json.dumps(inherited_binaries,indent=2)+'\n')
# A frozen reader set supersedes the older live-after-snapshot recovery tree.
# The current live sources are copied below, with their own exact difference map.
old_live=stage/'review/live_after_snapshot'
if old_live.exists():shutil.rmtree(old_live)

# Full-page renders of another author's source are working material, not
# deliverables. Preserve their identity and reading receipts without copying
# the source pages into a returned archive.
source_images=[]
source_folders=list((stage/'review').rglob('source_views'))
source_folders += list((stage/'review').rglob('acampo_source_check'))
source_folders += list((stage/'review').rglob('llt_ltyz_views'))
source_folders += list((stage/'review').rglob('*source_images'))
for source_folder_name in ['ac26_views','viaclovsky_log_views','thom_ce_views']:
 source_folders += list((stage/'review').rglob(source_folder_name))
for folder in source_folders:
 for f in folder.rglob('*'):
  if f.is_file() and f.suffix.lower() in {'.pdf','.png','.jpg','.jpeg','.webp','.txt'}:
   source_images.append({'working_path':str(f.relative_to(stage)),
                         'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),
                         'size_bytes':f.stat().st_size})
   f.unlink()
for rel in ['review/III/agent_source/UlmerUrzua2020v2_p6.png']:
 f=stage/rel
 if f.exists():
  source_images.append({'working_path':rel,'sha256':hashlib.file_digest(f.open('rb'),'sha256').hexdigest(),'size_bytes':f.stat().st_size})
  f.unlink()
if source_images:
 (stage/'review/SOURCE_PAGE_RENDER_IDENTITIES.json').write_text(
  json.dumps({'scope':'Working full-page source renders and their OCR transcriptions excluded; mathematical reading scopes remain in the corresponding source records.',
              'files':source_images},indent=2)+'\n')
# Keep only current-build reader images. Each older review has an immutable
# numbered checkpoint and its receipts; do not silently repeat its binaries.
import re
older_images=[]
# C2 numbering is independent of the inherited first-run sequence.  Explicit
# first-save records take precedence over any historical filename heuristic.
c2_registry_path=live/'records/C2/BINARY_FIRST_SAVE.json'
c2_registry=json.loads(c2_registry_path.read_text()) if c2_registry_path.exists() else {'files':[]}
c2_saved={item['path']:item for item in c2_registry['files']}
once_only_diagnostics={
 'review/III/agent_boundary/iii_j04_layout/check.pdf':9,
 'review/III/agent_boundary/iii_j05_layout/check.pdf':10,
 'review/III/agent_boundary/iii_j06_j07_layout/check.pdf':11,
 'review/III/agent_boundary/iii_j04_edit002_layout/check.pdf':12,
 'review/III/agent_boundary/iii_j04_canonical_layout/check.pdf':13,
 'review/III/agent_boundary/iii_reciprocal_join_layout/check.pdf':13,
 'review/I/arithmetic/torsion_period_layout/check.pdf':10,
}
for f in (stage/'review').rglob('*'):
 if f.is_file() and f.suffix.lower() in {'.pdf','.png','.jpg','.jpeg','.webp'}:
  rel=str(f.relative_to(stage))
  c2_record=c2_saved.get(rel)
  if c2_record is not None:
   digest=hashlib.file_digest(f.open('rb'),'sha256').hexdigest()
   if digest!=c2_record['sha256']:
    raise RuntimeError(f'Previously identified C2 binary changed: {rel}')
   if int(c2_record['first_checkpoint'])<int(a.number):
    if c2_record.get('status')!='saved':
     raise RuntimeError(f'Cannot omit an unsaved C2 binary: {rel}')
    older_images.append({'path':rel,'sha256':digest,
                         'checkpoint':c2_record['archive'],
                         'archive_member':c2_record.get('archive_member',rel),
                         'archive_parts':c2_record.get('archive_parts',[]),
                         'archive_sha256':c2_record.get('archive_sha256')})
    f.unlink()
   continue
  if any(part.startswith('C2_') for part in f.relative_to(stage).parts):
   continue
  first_checkpoint=once_only_diagnostics.get(rel)
  if first_checkpoint is not None and first_checkpoint<int(a.number):
   older_images.append({'path':str(f.relative_to(stage)),
                        'sha256':hashlib.file_digest(f.open('rb'),'sha256').hexdigest(),
                        'checkpoint':f'S6_PROOF_AND_PROVENANCE_checkpoint_{first_checkpoint:02d}.zip'})
   f.unlink();continue
  m=re.search(r'(?:checkpoint[_]?|pdf)(\d+)',str(f.relative_to(stage)))
  if m and int(m.group(1))<int(a.number):
   older_images.append({'path':str(f.relative_to(stage)),
                        'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),
                        'checkpoint':f'S6_PROOF_AND_PROVENANCE_checkpoint_{int(m.group(1)):02d}.zip'})
   f.unlink()
if older_images:
 (stage/'review/SUPERSEDED_READER_REFERENCES.json').write_text(
  json.dumps({'scope':'Earlier reviewed binaries are retained in the named immutable checkpoints; their textual receipts remain here.',
              'files':older_images},indent=2)+'\n')
# A superseded PDF/image is supplied once, in the checkpoint that records it.
# Its receipts and a stable reference remain in later recovery packages.
if int(a.number)>2:
 repair=stage/'review/production/checkpoint02_layout_repair'
 if repair.exists():
  for f in repair.rglob('*'):
   if f.is_file() and f.suffix.lower() in {'.pdf','.png','.jpg','.jpeg','.webp'}:f.unlink()
  (repair/'EARLIER_READER_REFERENCE.md').write_text('# Earlier layout evidence\n\nThe superseded Paper I PDF and the actually viewed page image are preserved in the first-run S6_PROOF_AND_PROVENANCE_checkpoint_02.zip, SHA256 e91df18a61d4935f66ef552c3415c41c938e797d32ea7bf151bb07e19b17dd5b. This is the original run, not the C2 numbering sequence. This later package retains the repair receipts and does not repeat those earlier binary readers.\n')
for src in live.glob('*.md'):cp(src,stage/src.name)
live_tool_changes=[]
for src in (live/'build').glob('*'):
 if src.is_file() and src.suffix in {'.py','.md','.json'}:
  frozen_tool=snap/'build'/src.name
  cp(frozen_tool if frozen_tool.exists() else src,stage/'build'/src.name)
  if src.suffix in {'.py','.md'} and (not frozen_tool.exists() or src.read_bytes()!=frozen_tool.read_bytes()):
   dest=stage/'review/live_after_snapshot/build'/src.name
   cp(src,dest)
   live_tool_changes.append({'path':str(dest.relative_to(stage)),
                            'live_sha256':hashlib.file_digest(src.open('rb'),'sha256').hexdigest(),
                            'frozen_sha256':hashlib.file_digest(frozen_tool.open('rb'),'sha256').hexdigest() if frozen_tool.exists() else None})
# The production receipts/logs belong to the frozen sources.
for sub in ['logs','environment_logs']:
 if (snap/'build'/sub).exists():shutil.copytree(snap/'build'/sub,stage/'build'/sub,dirs_exist_ok=True)
for name0 in ['build_report.json']:
 if (snap/'build'/name0).exists():cp(snap/'build'/name0,stage/'build'/name0)
cp(snap/'SOURCE_SNAPSHOT.json',stage/'SOURCE_SNAPSHOT.json')
for sub in ['remote_links','pdf_inspection','selected_final_views','actual_page_images']:
 if (stage/'review/production'/sub).exists():shutil.rmtree(stage/'review/production'/sub)
 if (snap/'review/production'/sub).exists():
  source_dir=snap/'review/production'/sub;target_dir=stage/'review/production'/sub
  if sub=='pdf_inspection':
   # Rendering may continue at a scheduled boundary. Capture only completed
   # paper summaries and their finished tables, never a directory being written.
   summary_path=source_dir/'summary.json';target_dir.mkdir(parents=True,exist_ok=True)
   observed=json.loads(summary_path.read_text()) if summary_path.exists() else {'papers':{}}
   for roman in observed.get('papers',{}):
    shutil.copytree(source_dir/roman,target_dir/roman)
   (target_dir/'summary.json').write_text(json.dumps(observed,indent=2)+'\n')
   (target_dir/'SCHEDULED_SCOPE.json').write_text(json.dumps({'completed_papers':list(observed.get('papers',{})),'scope':'Only completed mechanical rendering records captured at the scheduled boundary. All other papers remain pending; actual visual evidence is separate.'},indent=2)+'\n')
  else:shutil.copytree(source_dir,target_dir)
for src in (snap/'review/production').glob('ACTUAL_IMAGE_DELIVERY*.json'):
 cp(src,stage/'review/production'/src.name)
for src in (snap/'review/production').glob('*receipt.json'):
 cp(src,stage/'review/production'/src.name)
for src in (snap/'review/production').glob(f'checkpoint{a.number}_*_views'):
 if src.is_dir():shutil.copytree(src,stage/'review/production'/src.name,dirs_exist_ok=True)
changes=[]
supplement_changes=[]
build_complete=all((snap/f'papers/{r}/paper.pdf').exists() and (snap/f'build/logs/final/{r}.log').exists() for r in ['I','II','III','IV','V'])
if not build_complete and not a.allow_pending_build:
 raise RuntimeError('Matching reader build is incomplete; use the explicit pending-build option only for a scheduled recovery checkpoint.')
for roman in ['I','II','III','IV','V']:
 if (snap/f'papers/{roman}/computations').exists():
  shutil.copytree(snap/f'papers/{roman}/computations',stage/f'papers/{roman}/computations',ignore=shutil.ignore_patterns('__pycache__','*.pyc','*.json'))
 cp(snap/f'papers/{roman}/paper.tex',stage/f'papers/{roman}/paper.tex')
 if (snap/f'papers/{roman}/xref_in.tex').exists():
  cp(snap/f'papers/{roman}/xref_in.tex',stage/f'papers/{roman}/xref_in.tex')
 if build_complete:
  cp(snap/f'papers/{roman}/paper.pdf',stage/f'papers/{roman}/paper.pdf')
  cp(snap/f'papers/{roman}/paper.pdf',stage/f'papers/{roman}/records/build/paper.pdf')
  cp(snap/f'build/logs/final/{roman}.log',stage/f'papers/{roman}/records/build/paper.log')
 current=(live/f'papers/{roman}/paper.tex').read_bytes();frozen=(snap/f'papers/{roman}/paper.tex').read_bytes()
 if current!=frozen:
  dest=stage/f'review/live_after_snapshot/papers/{roman}/paper.tex';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(current)
  changes.append({'paper':roman,'frozen_sha256':hashlib.sha256(frozen).hexdigest(),'live_sha256':hashlib.sha256(current).hexdigest(),'path':str(dest.relative_to(stage))})
 # Preserve later own supplementary code as well as later TeX. Reader copies
 # remain the frozen versions; these paths belong only to live recovery.
 for src in (live/f'papers/{roman}/computations').glob('*'):
  if not src.is_file() or src.suffix not in {'.py','.md'}:continue
  old=snap/f'papers/{roman}/computations'/src.name
  new_bytes=src.read_bytes()
  old_bytes=old.read_bytes() if old.exists() else None
  if new_bytes!=old_bytes:
   dest=stage/f'review/live_after_snapshot/papers/{roman}/computations'/src.name
   cp(src,dest)
   supplement_changes.append({'paper':roman,'path':str(dest.relative_to(stage)),
                              'frozen_sha256':hashlib.sha256(old_bytes).hexdigest() if old_bytes is not None else None,
                              'live_sha256':hashlib.sha256(new_bytes).hexdigest()})
(stage/'review/live_after_snapshot').mkdir(parents=True,exist_ok=True)
(stage/'review/live_after_snapshot/RECOVERY.md').write_text('''# Live work after the reader snapshot\n\nThe papers/ tree is the exact frozen source and matching PDF build. These separate editable sources contain later work completed while that build ran. They have no matching PDF yet and are recovery material, not reader PDFs or readiness certificates. Resume by applying these current sources to the working papers and rebuilding; preserve the frozen readers as checkpoint evidence. The report and live reader records may describe these later changes.\n''')
(stage/'review/live_after_snapshot/changes.json').write_text(json.dumps(changes,indent=2)+'\n')
(stage/'review/live_after_snapshot/supplement_changes.json').write_text(json.dumps(supplement_changes,indent=2)+'\n')
(stage/'review/live_after_snapshot/build_tool_changes.json').write_text(json.dumps(live_tool_changes,indent=2)+'\n')
with (stage/'review/live_after_snapshot/RECOVERY.md').open('a') as recovery_note:
 recovery_note.write('\nLater supplementary programs and build tools are preserved in this same recovery tree where their bytes differ from the frozen build. Apply these paths to their corresponding papers/ and build/ locations as well. The three change lists identify those exact bytes.\n')
if not build_complete:
 (stage/'review/live_after_snapshot/RECOVERY.md').write_text('# Scheduled checkpoint with reader build pending\n\nThe papers/ tree contains the exact frozen build inputs, not a finished reader set. No PDF is represented as matching these sources. The current live sources in this directory contain later edits and are the newest editable state. Apply them over papers/ before continuing the edit; preserve the frozen inputs for the pending build. The build remains active in the originating environment. Its reproducible inputs and observed logs are included; readers will be included in the next scheduled checkpoint after completion. Parent13 holds the previously built readers, identified in RESTORE.json and the inherited evidence; their unchanged bytes are not repeated.\n')
 (stage/'BUILD_PENDING.md').write_text('# Reader build pending at the scheduled save\n\nGPT-6 Astra (OpenAI), ChatGPT Pro mode.\n\nThis is a scheduled recovery checkpoint. It preserves all five complete editable texts, the exact pending-build snapshot, later live text and private evidence. The linked reader build has not yet finished. There are no matching current PDFs in this checkpoint and no production or visual acceptance claim. Continue the build and edit; do not treat this archive as the final deliverable.\n')
# Never include a third-party source or a copied original attachment.
assert not (stage/'sources').exists()
manifest=[]
for f in sorted(stage.rglob('*')):
 if f.is_file():
  h=hashlib.sha256()
  with f.open('rb') as z:
   for block in iter(lambda:z.read(1024*1024),b''):h.update(block)
  manifest.append((str(f.relative_to(stage)),f.stat().st_size,h.hexdigest()))
with (stage/'MANIFEST.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['path','size_bytes','sha256']);w.writerows(manifest)
class Chunks:
 def __init__(self):self.total=0;self.part=0;self.handle=None;self.paths=[];self.used=0
 def writable(self):return True
 def seekable(self):return False
 def tell(self):return self.total
 def write(self,data):
  whole=len(data);view=memoryview(data)
  while view:
   if self.handle is None or self.used==95*1024*1024:
    if self.handle:self.handle.close()
    self.part+=1;path=out/(name+f'.zip.part{self.part:03d}');self.paths.append(path);self.handle=path.open('xb');self.used=0
   n=min(len(view),95*1024*1024-self.used);self.handle.write(view[:n]);view=view[n:];self.used+=n;self.total+=n
  return whole
 def flush(self):
  if self.handle:self.handle.flush()
 def close(self):
  if self.handle:self.handle.close()
chunks=Chunks()
with zipfile.ZipFile(chunks,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6,allowZip64=True) as z:
 for f in sorted(stage.rglob('*')):
  if f.is_file():z.write(f,str(f.relative_to(stage)))
chunks.close()
if len(chunks.paths)==1:
 final=out/(name+'.zip');chunks.paths[0].rename(final);chunks.paths=[final]
receipts=[]
for f in chunks.paths:
 h=hashlib.sha256()
 with f.open('rb') as z:
  for block in iter(lambda:z.read(1024*1024),b''):h.update(block)
 receipts.append({'path':str(f),'size_bytes':f.stat().st_size,'sha256':h.hexdigest()})
visual=snap/'review/production/selected_final_views'
visual_records=[str(f.relative_to(snap)) for f in visual.rglob('*') if f.is_file() and f.suffix.lower() in {'.json','.tsv','.md'}] if visual.exists() else []
for f in (snap/'review').rglob('*.json'):
 if a.number in f.name and ('visual_receipt' in f.name or 'PDF_CHECKPOINT' in f.name or 'CHANGED_PAGES_VIEW' in f.name):
  visual_records.append(str(f.relative_to(snap)))
visual_records=sorted(set(visual_records))
receipt={'run':'S6_PROOF_AND_PROVENANCE_C2','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'snapshot':str(snap),'reader_build_complete':build_complete,'files':receipts,'members':len(manifest)+1,'live_changes':changes,'visual_reading_evidence':visual_records,'visual_reading_limit':'Only the pages expressly identified as actually viewed in the frozen inspection records have visual reading evidence; rendering and page hashes are not visual reading.'}
(out/(name+'_packaging_receipt.json')).write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt,indent=2))
