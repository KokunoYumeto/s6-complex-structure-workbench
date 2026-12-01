#!/usr/bin/env python3
"""Run existing deterministic producers; compare every output without writing it."""
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch
from hashlib import sha256
import runpy
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
STAGE = ROOT/'agents/continuation12_IV_K107_text'
CODE = STAGE/'code'
sys.dont_write_bytecode = True
sys.path.insert(0,str(CODE))
checked = {}

def intercept_text(path,value,encoding=None,errors=None,newline=None):
    raw=value.encode(encoding or 'utf-8',errors or 'strict')
    assert newline in (None,'\n')
    assert path.is_file() and path.read_bytes()==raw, str(path)
    checked[str(path.relative_to(STAGE))]=sha256(raw).hexdigest()
    return len(value)

def intercept_bytes(path,value):
    assert path.is_file() and path.read_bytes()==value, str(path)
    checked[str(path.relative_to(STAGE))]=sha256(value).hexdigest()
    return len(value)

programs=['reconstruct_common.py','reconstruct_ends.py','compute_normals.py',
          'recheck_fans.py','check_surface_contractions.py','read_reconstruction.py']
for name in programs:
    tick=time.monotonic()
    print('RUN '+name,flush=True)
    stream=StringIO()
    with patch.object(Path,'write_text',intercept_text),patch.object(Path,'write_bytes',intercept_bytes),redirect_stdout(stream):
        runpy.run_path(str(CODE/name),run_name='__main__')
    out=stream.getvalue()
    saved=CODE/name.replace('.py','.out')
    assert saved.read_bytes()==out.encode(),str(saved)
    print(out,end='',flush=True)
    print('PASS '+name+'; output bytes and saved stdout identical; seconds '+format(time.monotonic()-tick,'.3f'),flush=True)
print('All '+str(len(checked))+' generated outputs reproduced byte for byte; frozen inputs unchanged.',flush=True)
print('These are exposed deterministic replays and tests, with no new blind-check or historical-atlas execution credit.',flush=True)
