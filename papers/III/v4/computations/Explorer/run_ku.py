#!/usr/bin/env python3
"""Reproduce the 50 filling inputs and four separate clutch pairs of Paper III.

The saved responses come from Philip Engel’s Threefold Explorer. GPT-6 Astra
(OpenAI), ChatGPT Pro mode, wrote the mathematical programs.

Loader by gpt-6.3-astra (OpenAI), in Codex at reasoning effort ultra. File
handling and output by the same model at reasoning effort max.
"""
from pathlib import Path
import argparse, csv, hashlib, json, os, re, shutil, subprocess, sys, tempfile

HERE=Path(__file__).resolve().parent
CODE=HERE.parents[1]/"code"
PIN="cfe53e0454fdd167adfab00c69e602341b105e40"
ARCHIVE="tag02KU_responses.py"
MATRIX="tag02KU_matrices.py"
FILES={
    ARCHIVE:"77432353b5ca5e66b53e96ed26512528aa8aa3bbc1874601ecd8ece5d16ee35e",
    MATRIX:"54ae2743d6b120a2d105895b3ab78fa86821ec4f4f860ebd33914cd5f6304006",
    "configuration_rows.tex":"d319f352db492cd039acf2e0bcbe0148a7ce33cca4ac33dea97f8e979baf764f",
    "responses.tsv":"2e4bc1f65b2ba9a3cf133c164e198c44570e4ed79195b928dee4bc6c268da926",
}

def checked_load(path,checksum):
    data=path.read_bytes()
    if hashlib.sha256(data).hexdigest()!=checksum:
        raise ValueError(f"Unexpected data in {path.name}")
    return data

def run(folder,args):
    root=folder/"III"
    inputs=root/"computations"/"Explorer"
    rows=checked_load(HERE/"configuration_rows.tex",FILES["configuration_rows.tex"])
    saved=list(csv.DictReader(checked_load(HERE/"responses.tsv",FILES["responses.tsv"]).decode("utf-8").splitlines(),delimiter="\t"))
    if len(saved)!=58 or len({r["file"] for r in saved})!=58:
        raise ValueError("Expected 58 distinct response files.")
    raw=inputs/"responses"
    raw.mkdir(parents=True)
    (inputs/"configuration_rows.tex").write_bytes(rows)
    for record in saved:
        name=record["file"]
        if not re.fullmatch(r"(?:all21|semistable)_[a-zA-Z0-9_]+\.json",name):
            raise ValueError(name)
        (raw/name).write_bytes(checked_load(HERE/"responses"/name,record["sha256"]))
    program=ARCHIVE if args.engine is None else MATRIX
    local=root/"code"/program
    local.parent.mkdir()
    local.write_bytes(checked_load(CODE/program,FILES[program]))
    if args.engine is not None:
        if not args.output or args.output.exists():
            raise ValueError("Choose an unused --output directory for the matrix calculation.")
        db=args.engine/"api"/"engine"
        receipt=args.engine/"explorer_sources.json"
        meta=json.loads(receipt.read_text(encoding="utf-8"))
        if meta["repository_commit"]!=PIN or len(meta["sources"])!=21:
            raise ValueError("The local engine differs from the cited commit.")
        expected={Path(r["file"]).name:r["sha256"] for r in csv.DictReader((HERE/"explorer_files.tsv").read_text(encoding="utf-8").splitlines(),delimiter="\t") if r["file"].startswith("api/engine/")}
        if {r["name"]:r["sha256"] for r in meta["sources"]}!=expected:
            raise ValueError("The engine manifest does not match the cited version.")
        work=folder/"engine"
        work.mkdir(parents=True)
        for name,digest in expected.items():
            (work/name).write_bytes(checked_load(db/name,digest))
        import tarfile
        with tarfile.open(work/"local_model_database.tar.gz","r:gz") as archive:
            for file in archive:
                if file.isdir():
                    continue
                if not file.isfile() or not re.fullmatch(r"local_model_database/(?:index|(?:objects|formulas)/[a-f0-9]{64})\.json",file.name):
                    raise ValueError(file.name)
                out=work/file.name
                out.parent.mkdir(parents=True,exist_ok=True)
                with archive.extractfile(file) as s, out.open("xb") as target:
                    shutil.copyfileobj(s,target)
        result=root/"results"
        result.mkdir()
        shutil.copyfile(receipt,result/receipt.name)
    env=os.environ.copy()
    env.pop("PYTHONOPTIMIZE",None)
    env["PYTHONDONTWRITEBYTECODE"]="1"
    if args.engine is not None:
        env["DOT_SAGE"]=str(folder/"sage")
    subprocess.run([sys.executable,"-B","-X","utf8",str(local)],cwd=root,env=env,check=True)
    if args.engine is not None:
        # Export the data without trying to set POSIX modes on a shared drive.
        args.output.mkdir(parents=True)
        for src in result.rglob("*"):
            if src.is_file():
                dest=args.output/src.relative_to(result)
                dest.parent.mkdir(parents=True,exist_ok=True)
                with src.open("rb") as source, dest.open("xb") as target:
                    shutil.copyfileobj(source,target)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine",type=Path,help="Local directory produced by prepare_explorer.py. Requires SageMath 10.9.")
    parser.add_argument("--output",type=Path,help="New directory for the matrix witnesses.")
    args=parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="paper-III-") as directory:
        run(Path(directory),args)

if __name__=="__main__":
    main()

