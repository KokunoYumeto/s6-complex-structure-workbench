"""Whole-page raster comparison for retained actual observations; no reading credit."""
from pathlib import Path
import hashlib,json,datetime,fitz
B=Path('/workspace/scratch/cec78598765b');W=B/'restored/S6_SERIES_PUBLISH_checkpoint_117';D=Path(__file__).parent
for paper in ('I','V'):
 old=B/'tmp/methodology_image_baseline'/f'{paper}.pdf';new=W/f'S6_SERIES_PUBLISH_{paper}.pdf';src=W/f'S6_SERIES_PUBLISH_{paper}.tex'
 h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
 a=fitz.open(old);b=fitz.open(new);assert len(a)==len(b)
 data=[]
 for i in range(len(b)):
  x=a[i].get_pixmap(matrix=fitz.Matrix(1.6,1.6),alpha=False).tobytes('png');y=b[i].get_pixmap(matrix=fitz.Matrix(1.6,1.6),alpha=False).tobytes('png')
  data.append(dict(page=i+1,baseline_whole_png_sha256=hashlib.sha256(x).hexdigest(),current_whole_png_sha256=hashlib.sha256(y).hexdigest(),status='identical' if x==y else 'changed'))
 result=dict(paper=paper,date_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),renderer='PyMuPDF1.6 complete page PNG including footer',source_sha256=h(src),pdf_sha256=h(new),baseline_pdf_sha256=h(old),baseline_coverage=f'code/c232_i_v/{paper}_current_page_coverage.json',page_count=len(b),changed_pages=[r['page'] for r in data if r['status']=='changed'],page_data=data)
 (D/f'{paper}_comparison.json').write_text(json.dumps(result,indent=2)+'\n');print(paper,len(b),'changed',result['changed_pages'],flush=True)
