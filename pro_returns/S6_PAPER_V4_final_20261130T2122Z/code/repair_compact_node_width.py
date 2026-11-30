"""Preserve the exact width-edit program first executed inline.

The inline edit and defect V-01550 preceded this saved program. This saved
version verifies that existing recorded change, and supports replay of the
same one-token source replacement on the preceding working version.
"""
from pathlib import Path
import hashlib,json
OUT=Path(__file__).resolve().parents[1]
p=OUT/'S6_SERIES_PUBLISH_V.tex'
old='text width=3.5cm] (compact)'
new='text width=4.2cm] (compact)'
text=p.read_text();before=hashlib.sha256(p.read_bytes()).hexdigest()
if old in text:
    assert text.count(old)==1 and new not in text
    p.write_text(text.replace(old,new,1),newline='\n')
    disposition='replayed exact one-token replacement'
else:
    assert text.count(new)==1
    disposition='verified already-applied inline replacement V-01550'
print(json.dumps({'old':old,'new':new,'before_sha256':before,'after_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'disposition':disposition},indent=2))
