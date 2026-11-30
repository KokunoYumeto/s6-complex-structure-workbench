"""Repair the observed two-item spill page by rearranging the same diagram."""
from pathlib import Path
import csv,re
from datetime import datetime,timezone
csv.field_size_limit(10**9)
OUT=Path(__file__).resolve().parents[1];p=OUT/'S6_SERIES_PUBLISH_V.tex';old=p.read_text()
start=old.index(r'\begin{figure}[htbp]\centering',old.index(r'\subsection{How the paper is organized}'))
end=old.index(r'\clearpage',start)
a=old[start:end];b=a
b=b.replace('text width=3cm] (local)','text width=4cm] (local)')
b=b.replace('text width=3cm] (compact) at (-2,-3.3)','text width=3.5cm] (compact) at (-2,-3.1)')
b=b.replace('text width=3cm] (family) at (-2,-4.8)','text width=3.5cm] (family) at (3,-3.1)')
b=b.replace(r'\begin{itemize}[leftmargin=*]',r'\begin{itemize}[leftmargin=*,itemsep=2pt,parsep=0pt]')
assert a!=b
assert re.findall(r'\\node\[[^]]*\] \(([^)]+)\).*?\{(.*?)\};',a)==re.findall(r'\\node\[[^]]*\] \(([^)]+)\).*?\{(.*?)\};',b)
assert re.findall(r'\\draw\[->\] \(([^)]+)\)--\(([^)]+)\)',a)==re.findall(r'\\draw\[->\] \(([^)]+)\)--\(([^)]+)\)',b)
new=old[:start]+b+old[end:];p.write_text(new)
f=OUT/'S6_SERIES_PUBLISH_defects_V.tsv'
with f.open() as stream:r=csv.DictReader(stream,delimiter='\t');fields=r.fieldnames;rows=list(r)
n=max(int(r['change_id'].split('-')[-1]) for r in rows if re.match(r'V-\d+$',r['change_id']))+1
r={k:'' for k in fields};r.update(change_id=f'V-{n:05d}',type='D14',statement_id='section1.6',old_location='initial v4 §1.6 diagram and Further results list',old_page='10–11 in v4_candidate_current',new_location='v4 §1.6 diagram and Further results list',new_page='pending rebuilt PDF',old_text=a,new_text=b,reason='Actual page-image reading found the last two Further results items isolated on an otherwise empty page11. Put the final diagram node beside its predecessor, widen three labels, and reduce only this list’s item spacing; every node label, edge and reference is identical.',review_status='root viewed candidate pages1–12; exact diagram/list edit; rebuilt page image pending',page_mapping_method='actual candidate images10–11; final rendering pending');rows.append(r)
with f.open('w',newline='') as stream:w=csv.DictWriter(stream,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
print('Rearranged the same six diagram nodes and six directed edges; no mathematical wording changed.')
