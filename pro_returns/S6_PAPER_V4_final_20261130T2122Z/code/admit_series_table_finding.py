"""Record the exact table disagreement and the authorized V-side decision."""
from pathlib import Path
import csv
from datetime import datetime,timezone
OUT=Path(__file__).resolve().parents[1]
p=OUT/'S6_PAPER_V4_findings_I_IV.tsv'
with p.open() as f:r=csv.DictReader(f,delimiter='\t');fields=r.fieldnames;rows=list(r)
with (OUT/'agents/v_dependencies/series_table_finding.tsv').open() as f:extra=list(csv.DictReader(f,delimiter='\t'))
ids={r['finding_id'] for r in rows}
rows.extend(r for r in extra if r['finding_id'] not in ids)
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
now=datetime.now(timezone.utc).isoformat()
note=f'\n## D-V4-007 — common series table — {now}\n\nThe five current inputs do not contain one identical series table. The options were to copy III, copy IV, or retain the I/II/PAPERS.md table shared by published V. Retain that common I/II/PAPERS.md table, including V’s I/III/IV inputs, and deliver the exact III/IV differences as V4-DEP-SERIES-TABLE for the series owner’s already-open five-paper P4 table task. This decides V’s row without modifying I–IV or claiming their tables already agree. The IV02JT dependency and checkpoint219 statement hash remain recorded.\n'
with (OUT/'OPEN_DECISIONS.md').open('a') as f:f.write(note)
print('Admitted series-table finding and recorded the V-side decision.')
