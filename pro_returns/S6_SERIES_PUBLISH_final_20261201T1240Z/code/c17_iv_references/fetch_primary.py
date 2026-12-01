from pathlib import Path
import urllib.request,concurrent.futures,hashlib,json,time
out=Path('/workspace/scratch/cec78598765b/scratch_checks/iv_references_primary');out.mkdir(exist_ok=True)
jobs={
'AtiyahBott1984':'https://www.math.stonybrook.edu/~mmovshev/MAT570Spring2008/BOOKS/atiyahbott_moment.pdf',
'AtiyahSinger1968IIIE':'https://math.uchicago.edu/~shmuel/tom-readings/AS%20III.pdf',
'Cerf1970':'https://www.numdam.org/item/PMIHES_1970__39__5_0.pdf',
'Davis1982':'https://people.math.osu.edu/davis.12/old_papers/AJM-82.pdf',
'FintushelPao1983D':'https://msp.org/pjm/1983/109-2/pjm-v109-n2-p09-p.pdf',
'Floyd1952':'https://www.ams.org/journals/tran/1952-072-01/S0002-9947-1952-0046039-4/S0002-9947-1952-0046039-4.pdf',
'mapsGriffiths68II':'https://publications.ias.edu/sites/default/files/periodsofintegralII68.pdf',
'Jiang2014':'https://archive.ymsc.tsinghua.edu.cn/pacm_download/613/12072-v4Regular_circle_actions_on_2-connected_7-manifolds.pdf',
'Jin2026':'https://arxiv.org/pdf/2608.26698v2',
'KarshonOrbitSlidesD':'https://www.fields.utoronto.ca/talk-media/1/23/28/slides.pdf',
'mapsKrylov03':'https://arxiv.org/pdf/math/0107005v1',
'Krylov2004':'https://arxiv.org/pdf/math/0409342v1',
'NemethiPinter2015Root':'https://ems.press/content/serial-article-files/43391?nt=1',
'Olbermann2010D':'https://msp.org/agt/2010/10-4/agt-v10-n4-p03-p.pdf',
'Sakai2015Root':'https://arxiv.org/pdf/1405.1947v2',
'Satriano2012':'https://msp.org/ant/2012/6-1/ant-v6-n1-p01-s.pdf',
'Smale1959E':'https://www.ams.org/journals/proc/1959-010-04/S0002-9939-1959-0112149-8/S0002-9939-1959-0112149-8.pdf',
'Takase2005':'https://arxiv.org/pdf/math/0506356v1',
'Wall1966VE':'https://link.springer.com/content/pdf/10.1007/BF01389738.pdf',
'mapsCrowleyNordstrom19':'https://arxiv.org/pdf/1406.2226v3',
'CrowleyNordstrom2020':'https://d-nb.info/1216213909/34',
'P4_BHPV2004':'https://link.springer.com/content/pdf/10.1007/978-3-642-57739-0.pdf',
'HaefligerSalem1991D':'https://link.springer.com/content/pdf/10.1007/BF02411354.pdf',
}
def fetch(item):
 key,url=item;dest=out/(key+'.pdf');row={'key':key,'url':url}
 try:
  if dest.exists():data=dest.read_bytes();row['cached']=True
  else:
   req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
   with urllib.request.urlopen(req,timeout=22) as r:data=r.read();row['resolved_url']=r.url
   if not data.startswith(b'%PDF'):raise ValueError('Response is not PDF: '+data[:80].decode(errors='replace'))
   dest.write_bytes(data)
  row.update(bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),path=str(dest),status='downloaded; unread')
 except Exception as e:row.update(status='retrieval failed',error=str(e))
 print(json.dumps(row),flush=True);return row
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:rows=list(pool.map(fetch,jobs.items()))
(out/'batch_fetches.json').write_text(json.dumps(rows,indent=2)+'\n')
