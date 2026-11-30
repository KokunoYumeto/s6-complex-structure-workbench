"""List exact rendered-page changes; image comparison awards no reading credit."""
from pathlib import Path
import argparse,json,csv
p=argparse.ArgumentParser();p.add_argument('before');p.add_argument('after');a=p.parse_args()
OUT=Path(__file__).resolve().parents[1]
before=json.loads((OUT/'code'/f'{a.before}_render.json').read_text())
after=json.loads((OUT/'code'/f'{a.after}_render.json').read_text())
old={p['page']:p for p in before['pages']};rows=[]
for page in after['pages']:
    prior=old.get(page['page']);changed=prior is None or prior['sha256']!=page['sha256']
    rows.append({'page':page['page'],'changed':str(changed).lower(),'before_image_sha256':prior['sha256'] if prior else '', 'after_image_sha256':page['sha256'],'image_path':page['path'],'reading_status':'pending' if changed else 'image unchanged from baseline'})
dest=OUT/f'S6_PAPER_V4_page_comparison_{a.before}_to_{a.after}.tsv'
with dest.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
print(json.dumps({'before':a.before,'after':a.after,'pages':len(rows),'changed_pages':[r['page'] for r in rows if r['changed']=='true'],'removed_pages':sorted(set(old)-{p['page'] for p in after['pages']})}))
