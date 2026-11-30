"""Preserve an incomplete pre-access attempt without required-check credit."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json

out=Path(__file__).resolve().parents[1]
check='PI-030K-B';replacement='PI-030K-E'
admissions=json.loads((out/'code/paper_i_admissions.json').read_text())
assert all(r['check_id']!=check for r in admissions)
folder=out/'agents/paper_i_b'/check
destination=folder/'workflow_exclusion.json'
assert not destination.exists()
now=datetime.now(timezone.utc).isoformat()
reason=('The frozen general self-crossing cohomology argument writes ordinary cohomology on connected strata without the required branch-orientation local system. Its comparison supplies the missing orientation/projector argument only after target-proof access. The complete target receives a fresh independent replacement.')
read_files=[]
for name in ['comparison.md','comparison_incidence.py','comparison_incidence.out','comparison_manifest.json']:
    data=(folder/name).read_bytes()
    read_files.append({'path':str((folder/name).relative_to(out.parent)),
                       'sha256':sha256(data).hexdigest(),'lines':len(data.splitlines())})
receipt={'check_id':check,'excluded_utc':now,'required_check_credit':False,
         'event_ever_admitted':False,'reason':reason,'replacement_check':replacement,
         'replacement_agent':'paper_i_e','decision':'D-V4-014',
         'root_diagnostic_read_scope':'Every comparison, program, complete output and manifest line was read; the post-access verification is retained without required-check credit.',
         'post_access_files_read':read_files}
destination.write_text(json.dumps(receipt,indent=2)+'\n')
path=out/'code/paper_i_reassignments.json'
assignments=json.loads(path.read_text())
assert check not in assignments
assignments[check]={'replacement':replacement,'agent':'paper_i_e','reason':reason+' Decision D-V4-014.'}
path.write_text(json.dumps(assignments,indent=2)+'\n')
with (out/'OPEN_DECISIONS.md').open('a') as handle:
    handle.write('\n## D-V4-014 — omitted branch-orientation coefficients — '+now+'\n\nCase: '+reason+' Options were to count the corrected post-access argument or preserve the incomplete attempt without credit and assign a fresh checker. The latter applies the same rule as D-V4-013. Root had read the frozen proof and had not detected this omission before release. No event was ever admitted for the attempt. Preserve its files, block its admission, and assign the complete target to a fresh instance with no access to this derivation or comparison. The printed complex-coefficient argument is verified in the diagnostic comparison; this establishes no error in the printed target.\n')
with (out/'PROGRESS_LEDGER.md').open('a') as handle:
    handle.write('\n## '+now+' — 030K independent-check replacement\n\nPI-030K-B is excluded from required credit for the omitted self-crossing orientation local system. Its complete diagnostic comparison is root-read and retained. No prior event is removed because none was admitted. PI-030K-E is the fresh full-target assignment; the total requirement remains84.\n')
print(json.dumps(receipt,indent=2))
