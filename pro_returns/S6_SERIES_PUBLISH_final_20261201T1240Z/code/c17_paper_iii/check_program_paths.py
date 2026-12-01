"""Check current printed program paths against the attached path list and records.

This verifies current identities and printed-path correspondence. It executes no
mathematical program and does not erase historical unavailable-digest limits.
"""
from pathlib import Path
import csv
import hashlib
import json
import re

root = Path(__file__).resolve().parents[2]
source = (root / "S6_SERIES_PUBLISH_III.tex").read_text()
programs = source.split(r"\section{Programs}", 1)[1].split(r"\begin{thebibliography}", 1)[0]
paths = re.findall(r"\\(?:nolinkurl|path)\{([^}]+)\}", programs)
records = list(csv.DictReader((root / "S6_SERIES_PUBLISH_records_III.tsv").open(), delimiter="\t"))
listed = set((root.parent / "REPOSITORY_PROGRAM_PATHS.txt").read_text().splitlines())
assert len(paths) == len(set(paths)) == len(records) == 182
assert set(paths) == {row["printed_path"] for row in records}
local_checked = 0
repository_only = []
for row in records:
    local = root / row["repository_path"]
    assert local.is_file() or row["repository_path"] in listed, row
    if local.is_file():
        digest = hashlib.sha256(local.read_bytes()).hexdigest()
        assert digest == row["sha256"], (row["printed_path"], digest, row["sha256"])
        local_checked += 1
    else:
        repository_only.append(row["repository_path"])
result = {
    "printed_paths": len(paths),
    "record_rows": len(records),
    "current_local_digest_agreements": local_checked,
    "attached_repository_path_matches_without_new_byte_check": repository_only,
    "replay_path_present": "code/S6_SERIES_PUBLISH_c9_ku_matrix_replay.py" in paths,
    "limits": "No mathematical execution credit. All eight prior-digest unknowns and every historical execution limit remain unchanged. Actual page visibility is a separate image-reading record.",
}
print(json.dumps(result, indent=2))
