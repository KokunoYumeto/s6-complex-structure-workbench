#!/usr/bin/env python3
"""Retrieve the files of Philip Engel’s Threefold Explorer at the cited commit.

Philip Engel’s MIT licence covers the engine source code. He reserves the
rights to the local-model database. Run with Python 3.12 or later and use a
new local directory. The JSON manifest permits a later offline check.

Loader by gpt-6.3-astra (OpenAI), in Codex at reasoning effort ultra.
"""
from pathlib import Path
import argparse, csv, hashlib, json, re, tarfile, urllib.request

PIN = "cfe53e0454fdd167adfab00c69e602341b105e40"
ROOT = "https://raw.githubusercontent.com/philip-engel/philip-engel.github.io/" + PIN + "/threefold-explorer/"
INDEX = Path(__file__).with_name("explorer_files.tsv")

def digest(data):
    return hashlib.sha256(data).hexdigest()

def validate(condition, message):
    if not condition:
        raise ValueError(message)

def prepare(destination, local=None):
    rows = list(csv.DictReader(INDEX.read_text(encoding="utf-8").splitlines(), delimiter="\t"))
    data_dir = destination / "api" / "engine"
    sources = []
    for row in rows:
        path = row["file"]
        validate(re.fullmatch(r"(?:api/engine/[a-z_]+(?:\.py|\.json|\.tar\.gz)|COPYRIGHT\.md|LICENSE-CODE\.txt|LICENSE-DOCUMENTATION\.md)",path), path)
        url = ROOT + path
        f = destination / path
        size = int(row["bytes"])
        if f.exists():
            data = f.read_bytes()
        elif local is not None:
            data = (local / path).read_bytes()
        else:
            req = urllib.request.Request(url,headers={"User-Agent":"Paper-III-Explorer-inputs"})
            with urllib.request.urlopen(req,timeout=60) as response:
                data = response.read(size+1)
        validate(len(data)==size and digest(data)==row["sha256"], "Unexpected contents for " + path)
        if not f.exists():
            f.parent.mkdir(parents=True,exist_ok=True)
            with f.open("xb") as target:
                target.write(data)
        if path.startswith("api/engine/"):
            sources.append({"name":f.name, "url":url, "bytes":size, "git_blob_sha1":row["git_blob_sha1"], "sha256":digest(data)})
    validate(len(sources)==21,"Incomplete engine input list")
    archive = data_dir / "local_model_database.tar.gz"
    files = 0
    with tarfile.open(archive, "r:gz") as tar:
        seen = set()
        for member in tar:
            name = member.name
            validate(name not in seen, "Repeated archive member " + name)
            seen.add(name)
            if member.isdir():
                validate(name in ("local_model_database","local_model_database/objects","local_model_database/formulas"), name)
                continue
            validate(member.isfile() and re.fullmatch(r"local_model_database/(?:index|(?:objects|formulas)/[a-f0-9]{64})\.json",name),name)
            with tar.extractfile(member) as target:
                data = target.read()
            f = data_dir / name
            if f.exists():
                validate(f.read_bytes()==data, "Existing data differ for " + name)
            else:
                f.parent.mkdir(parents=True,exist_ok=True)
                with f.open("xb") as target:
                    target.write(data)
            files += 1
    validate(files==1316,"Incomplete local-model database")
    details = {"repository_commit":PIN, "sources":sources}
    manifest = destination / "explorer_sources.json"
    if manifest.exists():
        validate(json.loads(manifest.read_text(encoding="utf-8"))==details,"Existing manifest differs")
    else:
        with manifest.open("x",encoding="utf-8",newline="\n") as out:
            json.dump(details,out,indent=2)
            out.write("\n")
    print("Verified 19 Python modules, the collision profiles, the archive and 1,316 database files.")
    print("Use the engine from",data_dir)
    print("Keep the database local. Philip Engel reserves the rights to this material in COPYRIGHT.md.")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination",type=Path,help="Local directory for the engine and data.")
    parser.add_argument("--local",type=Path,help="Read a local threefold-explorer directory without network access.")
    args=parser.parse_args()
    prepare(args.destination,args.local)

