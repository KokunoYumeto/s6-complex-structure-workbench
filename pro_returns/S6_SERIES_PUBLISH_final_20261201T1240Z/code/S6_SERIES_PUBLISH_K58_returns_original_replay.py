#!/usr/bin/env python3
"""Run three unchanged K58 arithmetic programs with exact path and report-clock fixtures."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,tempfile
A=Path(__file__).resolve().parent
if A.name=='code':A=A.parent/'agents/continuation14_IV_K58_returns'
P='S6_SERIES_PUBLISH_K58_returns_'
SOURCES={'global':('code/part3/source_global_groupoid.py','f0b75e66710bb1897edc3a1973d8dfcc379254e7654432b34db4a71328e50d29'),'corrected':('code/part3_root/physical_return_consequences.py','c78763a59e173733c3cdf0691d9c52400f97c0f88d8d064f1f06565d2f773acf'),'correction':('code/continuation_IV/verify_corrected_items.py','66e2fded94184aaa9507341a55c373ddbb0ab6e4e8e9ed18c2501d45c7f5567e')}
HISTORICAL={'global_historical.json':'2b13122578f838a5a941650cccbb5e5f5668a8d2750bdb1f9f912b6731207e39','corrected_historical.json':'3767db3dda6051de2cfaec8f7e523505a5867253cc55591c9eca4749f1abfafa'}
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--out-dir',type=Path,default=A);ap.add_argument('--check',action='store_true');args=ap.parse_args();payload={}
 for name,h in HISTORICAL.items():assert hashlib.sha256((A/(P+name)).read_bytes()).hexdigest()==h,name
 clock=json.loads((A/(P+'corrected_historical.json')).read_text())['utc'];assert clock=='2026-11-17T15:38:39.079043+00:00'
 with tempfile.TemporaryDirectory(prefix='S6_K58_originals_')as tmp:
  t=Path(tmp);(t/'analysis/continuation_IV').mkdir(parents=True)
  for name,(path,h)in SOURCES.items():
   raw=(A/(P+name+'_original.py')).read_bytes();assert hashlib.sha256(raw).hexdigest()==h
   target=t/path;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
   if name=='corrected':
    driver="import datetime,runpy,sys\nOld=datetime.datetime\nclass Fixed(Old):\n @classmethod\n def now(cls,tz=None):\n  value=Old.fromisoformat(sys.argv[2]);return value.astimezone(tz) if tz else value.replace(tzinfo=None)\ndatetime.datetime=Fixed\nrunpy.run_path(sys.argv[1],run_name='__main__')\n"
    command=[sys.executable,'-c',driver,str(target),clock]
   else:command=[sys.executable,str(target)]
   run=subprocess.run(command,cwd=t,capture_output=True,check=True);assert not run.stderr;payload[name+'_replay.stdout']=run.stdout;payload[name+'_replay.stderr']=run.stderr
  payload['global_replay.json']=(t/'code/part3/source_global_groupoid.json').read_bytes();payload['global_replay.out']=(t/'code/part3/source_global_groupoid.out').read_bytes();payload['corrected_replay.json']=(t/'code/part3_root/physical_return_consequences.json').read_bytes();payload['correction_replay.json']=(t/'analysis/continuation_IV/corrected_items_arithmetic.output.json').read_bytes()
  historical=json.loads((A/(P+'global_historical.json')).read_text());annotation=historical.pop('physical_line_correction_scope')
  assert (json.dumps(historical,indent=2)+'\n').encode()==payload['global_replay.json']
  restored=dict(historical);restored['physical_line_correction_scope']=annotation
  assert (json.dumps(restored,indent=2)+'\n').encode()==(A/(P+'global_historical.json')).read_bytes()
  payload['global_output_difference.json']=(json.dumps([dict(key='physical_line_correction_scope',historical=annotation,current=None)],indent=2)+'\n').encode()
  assert payload['corrected_replay.json']==(A/(P+'corrected_historical.json')).read_bytes()
  assert payload['global_replay.out']==payload['global_replay.stdout']
  global_data=json.loads(payload['global_replay.json']);corrected=json.loads(payload['corrected_replay.json']);correction=json.loads(payload['correction_replay.json'])
  assert global_data['checks']==215 and global_data['retained_relation']=='Z_T + Z_JT + 1 + I_T = 0 in Theta7'
  assert corrected['checks']==688 and len(corrected['paired_rows'])==128 and correction['count']==30
  assert [x['name']for x in correction['checks']if 'iv:correction:P3K.58'in x['labels']]==['dual characteristic index','cut-relation arithmetic']
  records={n:dict(bytes=len(b),sha256=hashlib.sha256(b).hexdigest())for n,b in payload.items()}
  summary=dict(result='PASS',global_checks=215,corrected_checks=688,corrected_parameter_rows=128,correction_checks=30,corrected_report_clock=clock,historical_json_byte_equal=['corrected'],global_historical_dictionary='Remove exactly physical_line_correction_scope to obtain the raw executable JSON; restore that complete dated annotation to recover the pinned historical JSON byte for byte.',unavailable_historical_outputs=['global standalone .out','correction verifier JSON'],scope='Original +1 cut relation and paired inputs remain unchanged. The distinct688-check corrected program is not identified with the older17-check event. The30-check verifier supplies only its dual-index and cut-arithmetic checks to K58. Full current JSON/output/stdout/stderr are reproduced; no geometric, independent or gated credit.',outputs=records)
  payload['original_replay.json']=(json.dumps(summary,indent=2)+'\n').encode()
 if not args.check:args.out_dir.mkdir(parents=True,exist_ok=True)
 for name,data in payload.items():
  path=args.out_dir/(P+name)
  if args.check:assert path.read_bytes()==data,name
  else:path.write_bytes(data)
 print('PASS:unchanged global215 and distinct corrected688 programs reproduce corrected complete historical JSON and the global reciprocal annotation dictionary; corrected report clock retained.')
 print('PASS:complete30-check correction verifier replay; K58 uses exactly dual-index and cut-relation arithmetic; historical correction JSON unavailable.')
 print('PASS:12 whole current payloads; all three complete stdout/stderr streams; historical+1 and all old event scopes retained.')
if __name__=='__main__':main()
