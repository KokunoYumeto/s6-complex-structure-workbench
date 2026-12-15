"""Record completed C2 K107 reconstruction without enlarging its scope."""
from pathlib import Path
import json,hashlib,datetime
HERE=Path(__file__).resolve().parent
TEX=HERE.parents[2]/'papers/IV/paper.tex';text=TEX.read_text()
events={}
names=['new_common_positive_regular.json','new_one_endpoint.json','new_infinity_endpoint.json','new_zero_endpoint.json','period_bounds_and_units.json','new_fixed_faces.json','new_normal_products.json','printed_classes.json','LOWER_DOUBLE_CHALLENGE.json']
for name in names:
    raw=json.loads((HERE/name).read_text())
    events[name]={k:raw[k] for k in ['status','utc','checks','seconds','counts','printed_comparison','source_bands','generic_counts','endpoint_counts','generic_curve_sum','generic_surface_sum','compact_sums','closed_pair'] if k in raw}
    if 'printed_comparison' in raw:assert all(row['match'] for row in raw['printed_comparison'].values())
artifacts=[]
for p in sorted(HERE.iterdir()):
    if p.is_file() and p.name!='NEW_RECONSTRUCTION_RECEIPT.json':
        content=p.read_bytes();artifacts.append({'path':p.name,'bytes':len(content),'sha256':hashlib.sha256(content).hexdigest()})
scopes=[]
for a,b in [('E150','E151'),('E151','E152'),('E152','E153'),('E153','E154'),('E154','E155'),('E156','E157'),('E157','E158')]:
    start=text.index('\\hypertarget{tag-'+a+'}');stop=text.index('\\hypertarget{tag-'+b+'}',start+1)
    body=text[start:stop]
    scopes.append({'from_tag':a,'to_before_tag':b,'sha256':hashlib.sha256(body.encode()).hexdigest(),'lines':body.count('\n')+1,'reading_scope':'E151/E152/E153/E154/E156/E157 complete actual proof; E150 native polygon/character/period/parent inputs, not an independently certified entire source construction.'})
receipt={'run':'S6_PROOF_AND_PROVENANCE_C2','credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','agent':'/root/later_state','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS_BOUNDED_NEW_RECONSTRUCTION','events':events,'artifacts':artifacts,'total_artifact_bytes':sum(r['bytes'] for r in artifacts),'actual_source_scopes':scopes,'independence':'All fan, endpoint, fixed-face and normal-product algorithms were authored in this C2 turn. No unavailable historical producer, historical cone inventory or normal-product array was imported. The supplied replay wrapper and the actual manuscript algorithms were read beforehand; that exposure is not hidden. These are independent implementations of the printed finite constructions, not independent proofs of every geometric input.','first_order_discrepancy':'The first sorted-column run produced a different valid regular subdivision,386/1232. It is retained. The explicit earlier K99/K101 convention sorts columns and swaps the final two for negative determinant before lexicographic cone selection. Changing only to that documented convention reproduces388/1236; root states it explicitly in E151.','not_claimed':['Execution or recovery of the unavailable six historical producer programs.','Independent analytic source/point Cartier extension or global geometric properness from finite checks alone.','Separate replay of the full358/5 contraction histories; generic products use the independent auxiliary localization route and recover363 total blowups.','A computation of the six lower/reference doubles or their physical attachment from these fans alone.','Whole-paper or whole-series certification.']}
(HERE/'NEW_RECONSTRUCTION_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'status':receipt['status'],'artifacts':len(artifacts),'bytes':receipt['total_artifact_bytes'],'closed_pair':events['new_normal_products.json']['closed_pair']}))
