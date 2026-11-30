"""Open the exact primary editions named by V; keep literature out of deliverables."""
from pathlib import Path
from datetime import datetime, timezone
import concurrent.futures,hashlib,json,subprocess,urllib.request
ROOT=Path(__file__).resolve().parents[2]
WORK=ROOT/'scratch_checks/primary';WORK.mkdir(parents=True,exist_ok=True)
OUT=ROOT/'S6_PAPER_V4'
sources=[
 ('CCPS_v3','https://www.maths.gla.ac.uk/~mpowell/large-homotopy-stable-class-v3.pdf','Definition 3.6 and Theorem 3.7(1), pages 12–14'),
 ('Kramer_Stolz','https://archive.ymsc.tsinghua.edu.cn/pacm_download/21/694-JDG-77-2-A1-kramer.pdf','Theorem A, printed page 178'),
 ('BHJ_2022','https://epub.ub.uni-muenchen.de/94856/1/computation-of-lattice-isomorphisms-and-the-integral-matrix-similarity-problem.pdf','Theorem 3.4 page 6; hypothesis H page 2; Algorithm 8.3 page 21'),
 ('Oka1_v5','https://arxiv.org/pdf/2303.15855v5','Definition 2.1 page 4; Proposition 7.13 pages 23–24'),
 ('DGKX_v1','https://arxiv.org/pdf/2610.00250v1','Lemmas 6.1–6.2 pages 74–75; Proposition 6.10 pages 79–80'),
 ('Yang_v1','https://arxiv.org/pdf/2609.29666v1','Theorem 8.7 and Corollary 8.8 pages 57–59'),
 ('Engel_v1','https://arxiv.org/pdf/2609.38442v1','Section 2 page 3'),
]

def fetch(s):
    key,url,locus=s;p=WORK/f'{key}.pdf'
    result={'key':key,'url':url,'requested_locus':locus,'opened_utc':datetime.now(timezone.utc).isoformat()}
    try:
        if not p.exists():
            q=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
            with urllib.request.urlopen(q,timeout=30) as r:data=r.read();result['http_status']=r.status
            assert data.startswith(b'%PDF'),f'Expected PDF; content prefix {data[:30]!r}'
            p.write_bytes(data)
        data=p.read_bytes();result.update(size=len(data),sha256=hashlib.sha256(data).hexdigest(),status='opened')
        r=subprocess.run(['pdftotext','-layout',str(p),str(p.with_suffix('.txt'))],capture_output=True,text=True)
        result['text_extraction_exit']=r.returncode
    except Exception as e:result.update(status='failed',error=str(e))
    return result

with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:result=list(pool.map(fetch,sources))
(OUT/'code/primary_input_openings.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
for row in result:print(json.dumps(row,ensure_ascii=False))
