from pathlib import Path
import fitz,hashlib,json,sys
W=Path(__file__).resolve().parents[2]
pdf=Path(sys.argv[1]);out=W/'code/c17_paper_i'
old=json.loads((W/'records/S6_SERIES_PUBLISH_I_page_coverage.json').read_text())
oldmap={p['page']:p for p in old['pages']}
doc=fitz.open(pdf);rows=[];changed=[]
render=out/'changed_pages';render.mkdir(exist_ok=True)
for i,p in enumerate(doc):
 data=p.get_pixmap(matrix=fitz.Matrix(1.6,1.6),alpha=False).tobytes('png');h=hashlib.sha256(data).hexdigest()
 match=oldmap.get(i+1,{}).get('image_sha256')==h
 rows.append({'page':i+1,'image_sha256':h,'unchanged_from_actual_previous_reading':match})
 if not match or i<17:
  (render/f'p{i+1:03d}.png').write_bytes(data)
 if not match:changed.append(i+1)
(out/'page_comparison.json').write_text(json.dumps({'pdf':str(pdf),'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'pages':len(doc),'changed_pages':changed,'unchanged_count':len(doc)-len(changed),'comparison':'entire fitz 1.6 page PNG including printed page number against attached actual prior readings','page_data':rows},indent=2))
print('pages',len(doc),'changed',len(changed),'unchanged',len(doc)-len(changed));print(changed)
