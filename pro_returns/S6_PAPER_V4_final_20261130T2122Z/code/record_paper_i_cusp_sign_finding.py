"""Record the proved 030M sign correction after its full targeted-check admission."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import json
import subprocess
import sys

out = Path(__file__).resolve().parents[1]
root = out.parent
check = 'PI-030M-A'
finding_id = 'V4-I-030M-LOOP-SIGN'
refined_id = 'S6_PAPER_V4:I-030M-positive-loop-sign'
event_id = 'S6_PAPER_V4:PI-030M-refutation'
admissions = json.loads((out / 'code/paper_i_admissions.json').read_text())
admission = next(item for item in admissions if item['check_id'] == check)
assert 'refut' in admission['outcome'].lower()

def rows(path):
    with path.open(newline='') as handle:
        return list(csv.DictReader(handle, delimiter='\t'))

def write_rows(path, values, fields):
    with path.open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(values)

source = out / 'S6_SERIES_PUBLISH_V.tex'
body = source.read_text().split('\\begin{document}', 1)[1]
terms = ['push:src:B.4.18', 'push:B418', 'tag-030M', 'partial cusp filling']
hits = {term: body.count(term) for term in terms}
dependencies = rows(out / 'S6_PAPER_V4_dependencies.tsv')
receiving = [row for row in dependencies if any(
    any(term in str(value) for term in ['push:src:B.4.18', 'push:B418', '030M'])
    for value in row.values())]
assert not any(hits.values()) and not receiving, (hits, receiving)
now = datetime.now(timezone.utc).isoformat()
evidence = (
    'The pre-access frozen PI-030M-A derivation constructs Dplus(s,j)=(s+1,j+1) '
    'and g0=Dplus^(-1), so g0(s,j)=(s-1,j-1). A positive based q loop lifts '
    'from (s,j) to (s+1,j); its prescribed endpoint map g0 returns it to '
    '(s,j-1). At j=0 this gives11, whereas the printed plus-one sentence gives1. '
    'The invariant coordinate y=exp(-2*pi*i*s/12)*rho^j satisfies y^12=q^(-1), '
    'and multiplication by a holomorphic twelfth root of H(q) identifies it '
    'with y^12=K=q^(-1)H(q). The full existence and affine overlap construction '
    'and all printed steps are checked in the admitted derivation/comparison.'
)
correction = (
    'Retain clockwise deck shift -1. Replace the claimed equivalent positive '
    'q-loop shift +1 by positive based-loop transport -1 under '
    'def:common-conventions. The forward positive logarithmic deck Dplus '
    'has shift +1; its inverse is the endpoint identification. Simultaneous '
    'relabeling conjugates the two equal g0/endpoint permutations by the same '
    'bijection and preserves their equality. Provisional refined statement id: '
    + refined_id + '; this is a run-local correction identifier, not a permanent tag.'
)
finding = dict(
    finding_id=finding_id, paper='I', statement='push:src:B.4.18', tag='030M',
    finding='The sentence equating clockwise cusp deck shift -1 with positive based q-loop shift +1 contradicts the paper\'s specified endpoint-identification convention.',
    evidence=evidence, proposed_correction=correction,
    effect_on_V='No receiving use in the current V body or complete dependency inventory. The clockwise finite-cap calculation at V lines14732-14782 was separately read: it uses its displayed finite boundary map and the established relative cusp diffeomorphism, with no invocation of this partial filling. The current source remains unchanged.',
    status='Literal sign equivalence refuted; complete construction with corrected positive-loop sign proved and supplied to the series owner. Paper I text unchanged.'
)
path = out / 'S6_PAPER_V4_findings_I_IV.tsv'
findings = rows(path)
assert all(row['finding_id'] != finding_id for row in findings)
write_rows(path, findings + [finding], list(findings[0]))

events_path = out / 'CHECK_EVENTS.tsv'
events = rows(events_path)
assert all(row['event_id'] != event_id for row in events)
kind = "refuted, with the refined statement's id"
event = {field: '' for field in events[0]}
event.update(
    statement_id='push:src:B.4.18', date=now[:10], who=admission['agent'] +
    '; GPT-6 Astra (OpenAI), ChatGPT Pro mode, inherited reasoning setting; no separate numerical setting exposed; root review in S6_PAPER_V4',
    type=kind, outcome=evidence + ' ' + correction,
    event_id=event_id, phase='S6_PAPER_V4 Paper I findings',
    source_file='S6_PAPER_V4/agents/paper_i_a/PI-030M-A/comparison.md',
    source_row='PI-030M-A', source_event_type=kind, evidence_group=check,
    publish_input_file='S6_series_I_public_v1.tex',
    publish_input_row=next(row['publish_input_row'] for row in events
                           if row['event_id'] == 'S6_PAPER_V4:' + check),
    date_utc=now,
    where='agents/paper_i_a/PI-030M-A/derivation.md; comparison.md; compute.py; compute.out; ' + refined_id,
)
write_rows(events_path, events + [event], list(events[0]))
receipt = dict(utc=now, finding_id=finding_id, refined_statement_id=refined_id,
               refutation_event_id=event_id, evidence_group=check,
               strong_check_credit='Exactly one targeted proof check, already admitted; this linked refutation adds no strong check.',
               V_source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
               body_terms_and_hits=hits, receiving_dependencies=receiving,
               additional_V_reading='Lines14732-14782: explicit finite-cap boundary and normal-angle maps, relative cusp diffeomorphism and collar gluing.',
               paper_I_source_sha256=hashlib.sha256((root / 'sources/S6_series_I_public_v1.tex').read_bytes()).hexdigest())
(out / 'code/paper_i_cusp_sign_finding_receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
with (out / 'OPEN_DECISIONS.md').open('a') as handle:
    handle.write('\n## D-V4-015 — proved sign refutation and its check count — ' + now + '\n\n'
                 'The030M check independently refutes one literal sign equivalence and proves the full construction with the corrected endpoint sign. Record its actual targeted proof check once, plus the user-required linked refutation event naming the run-local refined statement. The refutation is not a second strong check. Both records share PI-030M-A as their evidence group. This preserves the exact239-identity count and discloses that one checked printed assertion needs correction; no claim that the original false clause became true is made. Papers I-IV remain unchanged.\n')
with (out / 'PROGRESS_LEDGER.md').open('a') as handle:
    handle.write('\n### Paper I cusp-loop sign settled — ' + now + '\n\n'
                 + finding_id + ': positive based q-loop transport is -1 with the paper\'s stated clockwise endpoint map. The plus-one equivalence is refuted by the explicit0-to11 map. The complete corrected construction is proved, its exact refinement is recorded, and V has no receiving use. One targeted check and one linked non-strong refutation are recorded, with no double credit.\n')
with (out / 'code/recount_after_cusp_sign_finding.out').open('w') as handle:
    subprocess.run([sys.executable, str(out / 'code/recompute_counts.py')], stdout=handle, check=True)
print(json.dumps(receipt, indent=2))
