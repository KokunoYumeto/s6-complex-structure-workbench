"""Create isolated legacy/current TeX formats, using the supplied pinned runtime data.

Official software downloads are toolchain inputs, not mathematical literature.
This is a new compact implementation of the setup in the attached c13 helper.
"""
from pathlib import Path
import concurrent.futures, hashlib, json, os, shutil, subprocess, sys, urllib.request, zipfile

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'S6_PAPER_V4'
MODE=sys.argv[1] if len(sys.argv)>1 else 'legacy'
WORK=ROOT/'scratch_checks/tex_runtime'/MODE
LOCAL=WORK/'texmf'
for p in [LOCAL/'web2c', LOCAL/'tex/generic/config', LOCAL/'fonts/map/pdftex', WORK/'texmf-var', WORK/'texmf-config', WORK/'software']:
    p.mkdir(parents=True,exist_ok=True)

def environment():
    e=os.environ.copy()
    e['TEXMFVAR']=str(WORK/'texmf-var');e['TEXMFCONFIG']=str(WORK/'texmf-config')
    e['TEXMF']='{'+','.join(str(WORK/x) for x in ['texmf-config','texmf-var','texmf'])+',/etc/texmf,/usr/share/texmf,/usr/share/texlive/texmf-dist}'
    e['TEXFORMATS']=str(WORK/'texmf-var/web2c')+'//:'
    e['TEXMFDBS']='';e['MKTEXFMT']='0'
    return e

def run(name,cmd,cwd=WORK):
    r=subprocess.run(cmd,cwd=cwd,env=environment(),capture_output=True,text=True)
    for ext,t in [('out',r.stdout),('err',r.stderr)]:
        (OUT/'code'/f'tex_{MODE}_{name}.{ext}').write_text(t,newline='\n')
    print(name,'exit',r.returncode,flush=True)
    if r.returncode: raise RuntimeError(r.stdout[-2000:]+r.stderr[-2000:])
    return r

def fetch(asset):
    p=WORK/'software'/asset['name']
    if not p.exists():
        request=urllib.request.Request(asset['url'],headers={'User-Agent':'S6-Paper-V4-build-verification'})
        with urllib.request.urlopen(request,timeout=30) as r: data=r.read()
        p.write_bytes(data)
    data=p.read_bytes()
    assert len(data)==asset['size'],(p,len(data),asset['size'])
    assert hashlib.sha256(data).hexdigest()==asset['sha256'],p
    print('verified',p.name,len(data),asset['sha256'],flush=True)
    return p

spec=None
if MODE=='current':
    spec=json.loads((ROOT/'sources/S6_SERIES_PUBLISH_checkpoint_117/code/S6_SERIES_PUBLISH_c9_current_tex_sources.json').read_text())
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: archives=list(pool.map(fetch,spec['assets']))
    for p in archives:
        with zipfile.ZipFile(p) as z:
            for name in z.namelist():
                if name.startswith('tex/') and not name.endswith('/'):
                    assert '..' not in Path(name).parts
                    target=LOCAL/name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(z.read(name))

(LOCAL/'tex/generic/config/language.dat').write_text('english hyphen.tex\n=usenglish\n=USenglish\n=american\n')
config=LOCAL/'web2c/fmtutil.cnf'
config.write_text('pdflatex pdftex language.dat -translate-file=cp227.tcx *pdflatex.ini\n')
maps=[]
for name in ['cm.map','cmextra.map','symbols.map','euler.map','latxfont.map','rsfs.map','lm.map']:
    path=subprocess.run(['kpsewhich',name],env=environment(),capture_output=True,text=True,check=True).stdout.strip()
    maps.append(Path(path).read_text())
(LOCAL/'fonts/map/pdftex/pdftex.map').write_text('\n'.join(maps))
run('format',['fmtutil-user','--cnffile='+str(config),'--byfmt','pdflatex'])
if spec:
    for extra in spec.get('extra_sources',[]):
        p=fetch(extra)
        assert hashlib.sha1(f'blob {p.stat().st_size}\0'.encode()+p.read_bytes()).hexdigest()==extra['git_blob_sha1']
        run('aliascnt',['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error',r'\let\install=y\input{aliascnt.dtx}'],cwd=p.parent)
        target=LOCAL/'tex/latex/aliascnt/aliascnt.sty';target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(p.parent/'aliascnt.sty',target)
sample=r'''\documentclass{article}
\usepackage[T1]{fontenc}\usepackage{lmodern}\usepackage{amsmath,amsthm,aliascnt}
\usepackage{hyperref}\usepackage[nameinlink]{cleveref}
\newtheorem{theorem}{Theorem}[section]
\newaliascnt{lemma}{theorem}\newtheorem{lemma}[lemma]{Lemma}\aliascntresetthe{lemma}
\begin{document}\section{Runtime}
\makeatletter\typeout{V4-FORMAT: \fmtversion}\makeatother
\begin{theorem}\label{t}Counter.\end{theorem}
\begin{lemma}\label{l}Counter.\end{lemma}
\cref{t,l}. $\mathbb Z$.\end{document}
'''.replace('$\\mathbb Z$','$Z$')
(WORK/'runtime.tex').write_text(sample)
for i in [1,2]:run(f'smoke{i}',['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','runtime.tex'])
if MODE=='current':assert 'V4-FORMAT: 2026-11-01' in (WORK/'runtime.log').read_text()
wrapper='''from pathlib import Path
import os, subprocess, sys
r=Path(__file__).resolve().parents[2]
w=r/'scratch_checks/tex_runtime/MODE'
e=os.environ.copy()
e['TEXMFVAR']=str(w/'texmf-var');e['TEXMFCONFIG']=str(w/'texmf-config')
e['TEXMF']='{'+','.join(str(w/x) for x in ['texmf-config','texmf-var','texmf'])+',/etc/texmf,/usr/share/texmf,/usr/share/texlive/texmf-dist}'
e['TEXFORMATS']=str(w/'texmf-var/web2c')+'//:';e['TEXMFDBS']='';e['MKTEXFMT']='0'
sys.exit(subprocess.call(['pdflatex','-no-shell-escape',*sys.argv[1:]],env=e))
'''.replace('MODE',MODE)
(OUT/'code'/f'pdflatex_{MODE}.py').write_text(wrapper)
print('READY',MODE,flush=True)
