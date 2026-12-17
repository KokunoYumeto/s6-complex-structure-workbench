#!/usr/bin/env python3
"""Run a program listed in Paper III from the directory containing paper.tex.

PROGRAMS.tsv identifies the files. Each entry in computations/inputs.json
specifies a program and its inputs or selects one of the two Threefold
Explorer calculations.

Loader by gpt-6.3-astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import argparse
import gzip
import hashlib
import json
import os
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent


def checked(base, name, digest):
    path = (base / name).resolve()
    if not path.is_relative_to(base):
        raise ValueError(f"Unrecognised input path {name}")
    content = path.read_bytes()
    if path.suffix == ".gz":
        content = gzip.decompress(content)
    if hashlib.sha256(content).hexdigest() != digest:
        raise ValueError(f"Input checksum mismatch for {name}")
    return content


def prepare(key, spec, work, engine):
    if spec["mode"] != "direct" or sum(r["target"] == key for r in spec["inputs"]) != 1:
        raise ValueError(f"Missing or ambiguous program entry for {key}")
    for directory in spec["directories"]:
        base = (work / directory).resolve()
        if not base.is_relative_to(work):
            raise ValueError(directory)
        base.mkdir(exist_ok=True, parents=True)
    for entry in spec["inputs"]:
        target = (work / entry["target"]).resolve()
        if not target.is_relative_to(work):
            raise ValueError(entry["target"])
        src = entry["source"]
        if src.startswith("explorer/"):
            if engine is None:
                raise ValueError("This program needs --engine. See computations/Explorer/README.md.")
            data = checked(engine, src.removeprefix("explorer/"), entry["sha256"])
        else:
            data = checked(PAPER, src, entry["sha256"])
        if entry["target"] == key:
            if hashlib.sha256(data).hexdigest() != spec["execution_sha256"]:
                raise ValueError("Unexpected program digest")
        target.parent.mkdir(exist_ok=True, parents=True)
        target.write_bytes(data)


def run(key, spec, engine, output):
    if spec["mode"] in ("matrix", "responses"):
        args = [sys.executable, "-B", str(HERE / "Explorer/run_ku.py")]
        if spec["mode"] == "matrix":
            if engine is None or output is None:
                raise ValueError("Supply both --engine and --output for the SageMath calculation.")
            args.extend(["--engine", str(engine), "--output", str(output)])
        subprocess.run(args, cwd=PAPER, check=True)
        return
    if output is not None and output.exists():
        raise FileExistsError("Choose a new --output folder")
    with tempfile.TemporaryDirectory(prefix="iii-") as directory:
        work = Path(directory).resolve()
        prepare(key, spec, work, engine)
        env = os.environ.copy()
        env.pop("PYTHONOPTIMIZE", None)
        env["PYTHONPATH"] = str(work / "code/III")
        env["PYTHONNOUSERSITE"] = "1"
        for k in ("TEMP", "TMP", "TMPDIR"):
            env[k] = str(work / "tmp")
        subprocess.run([sys.executable, "-B", "-X", "utf8", key, *spec["arguments"]],
                       cwd=work, env=env, check=True)
        saved = []
        for name in spec["outputs"]:
            f = (work / name).resolve()
            if not f.is_relative_to(work) or not f.is_file():
                raise FileNotFoundError(f"Missing output {name}")
            saved.append((name, f))
        if output is not None:
            output.mkdir(parents=True)
            for name, src in saved:
                dest = output / Path(name).name
                if dest.exists():
                    raise FileExistsError(dest)
                dest.write_bytes(src.read_bytes())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("program", nargs="?", help="Path as printed, starting with code/")
    parser.add_argument("--list", action="store_true", help="List paths and required environments")
    parser.add_argument("--engine", type=Path, help="Local copy prepared by Explorer/prepare_explorer.py")
    parser.add_argument("--output", type=Path, help="New directory for output files")
    args = parser.parse_args()
    programs = json.loads((HERE / "inputs.json").read_text(encoding="utf-8"))
    if args.list:
        for path, spec in sorted(programs.items()):
            need = "SageMath 10.9, engine, output" if spec["mode"] == "matrix" else (
                "engine" if any(r["source"].startswith("explorer/") for r in spec.get("inputs", [])) else "offline")
            print(f"{path}\t{need}\t{spec['mode']}")
        return
    key = Path(args.program).as_posix() if args.program else ""
    if key not in programs:
        parser.error("Choose a listed program path. Use --list to display them.")
    run(key, programs[key], args.engine.resolve() if args.engine else None,
        args.output.resolve() if args.output else None)


if __name__ == "__main__":
    main()
