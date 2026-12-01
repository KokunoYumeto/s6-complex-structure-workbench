#!/usr/bin/env python3
"""Exact entry to an unchanged bounded K31 checker and its complete outputs.

The original source and frozen inputs remain at the explicit supplying paths.
This entry maps their complete JSON and stdout to code/ without altering the
algorithm or its mathematical scope. No topology or independent proof credit.
"""
from pathlib import Path
import argparse
import hashlib
import os
import subprocess
import sys
import tempfile

ROOT=next(p for p in [*Path(__file__).resolve().parents,Path.cwd()] if (p/'S6_SERIES_PUBLISH_IV.tex').exists())
SPEC={'directory': 'agents/continuation14_IV_K31', 'algorithm': 'S6_SERIES_PUBLISH_K31_product_maps.py', 'algorithm_sha256': '7ade372e527cb024727984cab8ed86cb914d3265c579bb10fa8436bcfd73188c', 'json': 'S6_SERIES_PUBLISH_K31_product_maps.json', 'json_sha256': 'aa4eac2b39059c3d5cab4dc5e5dd79bdc054376f4a0e904edcaef5a224bb7c84', 'stdout': 'S6_SERIES_PUBLISH_K31_product_maps.out', 'stdout_sha256': '13e38eac0ac652be253910ba2d014ed1bbefbbffe7c1b759cd1930e0c3a508fc', 'count': 45}
NAME='S6_SERIES_PUBLISH_K31_product_maps'

def checked(path,digest):
    raw=path.read_bytes()
    assert b'\r' not in raw and hashlib.sha256(raw).hexdigest()==digest,path
    return raw

def main(out):
    source=ROOT/SPEC['directory'];algorithm=source/SPEC['algorithm']
    raw=checked(algorithm,SPEC['algorithm_sha256'])
    expected=checked(source/SPEC['json'],SPEC['json_sha256'])
    expected_stdout=checked(source/SPEC['stdout'],SPEC['stdout_sha256'])
    env=dict(os.environ);env['PYTHONDONTWRITEBYTECODE']='1'
    with tempfile.TemporaryDirectory(prefix='S6_SERIES_PUBLISH_K31_code_') as temp:
        target=Path(temp)
        if 'input' in SPEC:
            # Preserve the original relative input/output names and every source byte.
            program=target/SPEC['algorithm'];program.write_bytes(raw)
            (target/SPEC['input']).write_bytes(checked(source/SPEC['input'],SPEC['input_sha256']))
            command=[sys.executable,str(program)]
        else:
            # The original parser's output option leaves its frozen source inputs intact.
            command=[sys.executable,str(algorithm),'--out-dir',str(target)]
        run=subprocess.run(command,cwd=ROOT,capture_output=True,check=True,env=env)
        assert not run.stderr and run.stdout==expected_stdout
        actual=(target/SPEC['json']).read_bytes()
        assert actual==expected
    out.mkdir(parents=True,exist_ok=True)
    (out/(NAME+'.json')).write_bytes(actual)
    (out/(NAME+'.out')).write_bytes(run.stdout)
    sys.stdout.buffer.write(run.stdout)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out-dir',type=Path,default=ROOT/'code')
    main(parser.parse_args().out_dir)
