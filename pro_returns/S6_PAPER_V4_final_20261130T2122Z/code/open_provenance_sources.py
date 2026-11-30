"""Open remaining exact primary references and named public links.

Sources and extracted text remain temporary; only retrieval receipts are delivered.
"""
from pathlib import Path
from datetime import datetime,timezone
import concurrent.futures,hashlib,json,subprocess,urllib.request
ROOT=Path(__file__).resolve().parents[2];WORK=ROOT/'scratch_checks/primary';OUT=ROOT/'S6_PAPER_V4'
sources=[
('LieGroups2016','https://math.berkeley.edu/~serganov/261/part1.pdf','section 7.3 printed page 129','pdf'),
('Deligne1971','https://www.numdam.org/article/PMIHES_1971__40__5_0.pdf','Definition4.2.4 and Proposition4.2.5 p44;Theorem4.2.6 p45','pdf'),
('ForstnericPrezelj_v3','https://arxiv.org/pdf/math/0101040v3','Theorem1.2 page3','pdf'),
('PetersSterk2024','https://www-fourier.univ-grenoble-alpes.fr/~peters/Books/QuadraticForms/QuadForms.pdf','Theorem2.2.1 page61','pdf'),
('Hirzebruch','https://hirzebruch.mpim-bonn.mpg.de/id/eprint/114/1/M2_Topological%20methods.pdf','Theorems24.5.3–24.5.4 printed pages183–184','pdf'),
('TeschlODE','https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf','Lemma2.7 and equation2.36 pages42–43','pdf'),
('DLMF_Cauchy','https://dlmf.nist.gov/1.9','section1.9(iii) equations1.9.30–31','html'),
('CC0','https://creativecommons.org/publicdomain/zero/1.0/','canonical dedication','html'),
('Records_V','https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/main/RECORDS.md#paper-v','Paper V records page','html'),
('Pinned_commit','https://github.com/KokunoYumeto/s6-complex-structure-workbench/commit/a02f2eacf5a8c3db7cf8cdfcdba50c0002ee91c7','printed full commit','html'),
]
def fetch(s):
    key,url,locus,kind=s;p=WORK/f'{key}.{kind}'
    r={'key':key,'url':url,'requested_locus':locus,'opened_utc':datetime.now(timezone.utc).isoformat()}
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
        with urllib.request.urlopen(req,timeout=30) as response:
            data=response.read();r.update(http_status=response.status,final_url=response.url)
        assert kind!='pdf' or data.startswith(b'%PDF')
        p.write_bytes(data);r.update(size=len(data),sha256=hashlib.sha256(data).hexdigest(),status='opened')
        if kind=='pdf':
            c=subprocess.run(['pdftotext','-layout',str(p),str(p.with_suffix('.txt'))],capture_output=True,text=True)
            r['text_extraction_exit']=c.returncode
    except Exception as e:r.update(status='failed',error=str(e))
    return r
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:result=list(pool.map(fetch,sources))
(OUT/'code/provenance_source_openings.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
for row in result:print(json.dumps(row,ensure_ascii=False))
