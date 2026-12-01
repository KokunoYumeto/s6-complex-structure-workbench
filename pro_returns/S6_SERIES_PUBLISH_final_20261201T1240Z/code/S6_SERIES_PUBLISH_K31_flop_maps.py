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
SPEC={'directory': 'agents/continuation14_IV_K31_flop_review', 'algorithm': 'S6_SERIES_PUBLISH_K31_flop_algebra.py', 'algorithm_sha256': '6c04f4491e347a91400ca840018a35cf0dadb2a3dd52e2199fe1dcd9ac53efb1', 'json': 'S6_SERIES_PUBLISH_K31_flop_algebra.json', 'json_sha256': '66e9d8f48ab8f258e89a749536f73fa41a877648a24fe57d90d15df448d1df20', 'stdout': 'S6_SERIES_PUBLISH_K31_flop_algebra.out', 'stdout_sha256': 'b9a2603ff3e89a068d9c809c7222e75d419e916a49c31166286ee9a129c1b5cc', 'count': 71, 'input': 'S6_SERIES_PUBLISH_K31_flop_checker_input.tex', 'input_sha256': '2994d5b242fca61ab89018a974f65cadfaf69d4c9507a93be976a38b501555a9'}
NAME='S6_SERIES_PUBLISH_K31_flop_maps'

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
