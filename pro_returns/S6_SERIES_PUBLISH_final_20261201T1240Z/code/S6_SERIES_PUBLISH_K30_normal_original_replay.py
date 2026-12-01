#!/usr/bin/env python3
"""Reproduce all current K30 original-program outputs, including the full failure."""
from pathlib import Path
import hashlib,json,shutil,subprocess,sys,tempfile
A=Path(__file__).resolve().parent;P='S6_SERIES_PUBLISH_K30_normal_'
INPUTS=['general_original.py','typed_original.py','one_input.json','joint_input.json','exact_source_receipts.json','original_fixture.json','original_run.py']
OUTPUTS=['general_stdout.txt','general_stderr.txt','typed_stdout.txt','typed_stderr.txt','typed_current.json','original_run_report.json']
def read(n):return (A/(P+n)).read_bytes()
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 pair=json.loads(read('original_run_control_pair.json'))
 assert pair['old'].encode()==read('original_run_before_line_guard.py') and pair['new'].encode()==read('original_run.py')
 assert pair['old'].count(pair['local_old'])==1 and pair['old'].replace(pair['local_old'],pair['local_new'],1)==pair['new']
 assert pair['new'].replace(pair['local_new'],pair['local_old'],1)==pair['old']
 assert b"'source_line': 58" in read('original_run_line_guard_failure.err') and read('original_run_line_guard_failure.out')==b''
 with tempfile.TemporaryDirectory(prefix='s6-k30-replay-') as d:
  tmp=Path(d)
  for name in INPUTS:shutil.copyfile(A/(P+name),tmp/(P+name))
  run=subprocess.run([sys.executable,str(tmp/(P+'original_run.py'))],capture_output=True)
  assert run.returncode==0 and run.stderr==b'',run.stderr.decode()
  assert run.stdout==read('original_run.out') and read('original_run.err')==b''
  for name in OUTPUTS:assert (tmp/(P+name)).read_bytes()==read(name),name
  for name in INPUTS:assert (tmp/(P+name)).read_bytes()==read(name),name
 print(json.dumps({'result':'PASS','complete_outputs':len(OUTPUTS),'complete_producer_stdout':1,'unchanged_programs':2,'whole_pinned_inputs':2,'expected_original_failure_reproduced':True,'typed_current_json_reproduced':True,'historical_typed_json_equality':False,'report_clock_input':json.loads(read('original_fixture.json'))['report_clock_utc'],'outputs':{n:sha(read(n)) for n in OUTPUTS}},sort_keys=True))
if __name__=='__main__':main()
