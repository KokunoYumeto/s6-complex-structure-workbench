"""Locate every printed IV program and verify exact pinned SHA-256 values.

Fetched bytes are hash inputs only, outside the deliverable tree. No fetched
program is executed and no new mathematical conclusion comes from this check.
Use --prepare before the Code Mode fetch; --finish after its byte responses.
"""
from pathlib import Path
from datetime import datetime,timezone
import argparse,base64,csv,hashlib,json,re,collections
W=Path(__file__).resolve().parents[1];B=W.parent;ROOT=W.parents[1]
COMMIT='a02f2eacf5a8c3db7cf8cdfcdba50c0002ee91c7'
p=argparse.ArgumentParser();p.add_argument('--prepare',action='store_true');p.add_argument('--finish',action='store_true');a=p.parse_args()
s=(W/'S6_SERIES_PUBLISH_IV.tex').read_text();i=s.index(r'\section{Programs}')
table=s[i:s.index(r'\begin{thebibliography}',i)]
paths=re.findall(r'\\nolinkurl\{([^}]+)\}',table);assert len(paths)==len(set(paths))==216
repo={x for x in(B/'REPOSITORY_PROGRAM_PATHS.txt').read_text().splitlines()if not x.startswith('#')}
requests=[]
for path in paths:
 if(W/path).is_file():continue
 candidates=[x for x in repo if x.endswith('/'+path)];preferred=[]
 for prefix in ['pro_returns/S6_SERIES_GRIND_checkpoint_10_20261120T0211Z/',
                'pro_returns/S6_10_PAPERS_checkpoint_15_20261119T1045Z/',
                'pro_returns/S6_06_BLIND_checkpoint_21_20261117T2050Z/']:
  preferred=[x for x in candidates if x.startswith(prefix)]
  if preferred:break
 if not preferred:preferred=candidates
 assert preferred,path
 preferred.sort(key=lambda q:(0 if'/replay_order_three/'in q else 1,q))
 local=[q for q in[B/'S6_PUBLISH_programs'/path,B/'S6_PUBLISH_programs'/path.removeprefix('code/')]if q.is_file()]
 requests.append({'printed_path':path,'repository_paths':preferred,'local_path':str(local[0])if local else ''})
reqpath=ROOT/'tmp/c17_program_requests.json'
if a.prepare:
 reqpath.write_text(json.dumps(requests,indent=2)+'\n')
 print(json.dumps({'requests_file':str(reqpath),'printed_remote_paths':len(requests),'pinned_candidate_paths':sum(len(r['repository_paths'])for r in requests)}));raise SystemExit
raw=json.loads((ROOT/'tmp/c17_program_remote_hash_inputs_all.json').read_text());metadata={};byprint=collections.defaultdict(list)
for row in raw:
 assert not row.get('error')and not row['response'].get('isError'),row['path']
 data=row['response']['structuredContent'];assert data['encoding']=='base64'
 content=base64.b64decode(data['content']);sha256=hashlib.sha256(content).hexdigest()
 blobsha=hashlib.sha1(b'blob '+str(len(content)).encode()+b'\0'+content).hexdigest()
 assert blobsha==data['sha'],row['path']
 item=dict(printed_path=row['printed_path'],repository_path=row['path'],sha256=sha256,size=len(content),
           git_blob_sha=blobsha,commit=COMMIT,url=data['display_url'])
 metadata[row['path']]=item;byprint[row['printed_path']].append(item)
rows=[]
for path in paths:
 local=W/path
 if local.is_file():
  rows.append(dict(printed_path=path,repository_path=path,sha256=hashlib.sha256(local.read_bytes()).hexdigest(),
   hash_evidence='Actual current checkpoint code bytes',path_evidence='Current checkpoint code path',commit='To be included in the user-managed repository update'))
  continue
 req=next(r for r in requests if r['printed_path']==path)
 matches=[metadata[x]for x in req['repository_paths']]
 assert len({x['sha256']for x in matches})==1,(path,matches)
 chosen=matches[0];assert chosen['repository_path']in repo
 if req['local_path']:
  assert hashlib.sha256(Path(req['local_path']).read_bytes()).hexdigest()==chosen['sha256'],path
 rows.append(dict(printed_path=path,repository_path=chosen['repository_path'],sha256=chosen['sha256'],
  hash_evidence='SHA-256 of exact pinned GitHub base64 bytes; Git blob SHA independently verified'+('; attached bytes also identical'if req['local_path']else''),
  path_evidence='Attached REPOSITORY_PROGRAM_PATHS.txt; competing selected paths have identical bytes',commit=COMMIT))
out=W/'S6_SERIES_PUBLISH_records_IV.tsv'
with out.open('w',newline='')as f:
 wr=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');wr.writeheader();wr.writerows(rows)
mp=W/'code/c17_pinned_program_hashes.tsv'
with mp.open('w',newline='')as f:
 wr=csv.DictWriter(f,fieldnames=list(next(iter(metadata.values()))),delimiter='\t',lineterminator='\n');wr.writeheader();wr.writerows(sorted(metadata.values(),key=lambda x:x['repository_path']))
result={'utc':datetime.now(timezone.utc).isoformat(),'printed_paths':len(rows),'current_code':sum(r['repository_path']==r['printed_path']for r in rows),
 'pinned_repository_paths':len(requests),'candidate_byte_hashes_verified':len(metadata),
 'competing_candidates_with_different_bytes':0,'attached_programs_matched_to_pinned_bytes':sum(bool(r['local_path'])for r in requests),
 'missing_paths':0,'scope':'File-location and exact-byte verification only; no mathematical program was run or credited.'}
(W/'code/c17_program_records.out').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
