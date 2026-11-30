"""Expose exact statements and definitions, never printed proofs, to fresh checkers."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re

root = Path(__file__).resolve().parents[2]
catalog = json.loads((root / 'scratch_checks/paper_i_catalog.json').read_text())
records = []
for row in catalog:
    statement = row['statement']
    assert r'\begin{proof}' not in statement
    statement = re.sub(r'^\\StatementRecord[^\n]*\n', '', statement, flags=re.M)
    records.append({'statement_id': row['sid'], 'labels': row['owned_labels'],
                    'source_line': row['line'], 'statement': statement})
dest = root / 'scratch_checks/paper_i_packets/ALL_STATEMENTS_ONLY.json'
dest.write_text(json.dumps(records, ensure_ascii=False, indent=2) + '\n')
source = root / 'sources/S6_series_I_public_v1.tex'
receipt = {'created_utc': datetime.now(timezone.utc).isoformat(),
           'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
           'statement_count': len(records), 'path': str(dest.relative_to(root)),
           'sha256': hashlib.sha256(dest.read_bytes()).hexdigest(),
           'scope': 'Exact statement/definition environments only; no printed proof, prior check, count, or checker derivation.'}
(root / 'S6_PAPER_V4/code/paper_i_statement_catalog_receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(receipt, indent=2))
