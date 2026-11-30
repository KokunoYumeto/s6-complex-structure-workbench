"""Create statement-only checker packets and separately guarded printed proofs.

The packets are reproducible temporary extracts, excluded from returned ZIPs.
Only the root releases a proof after reading the saved derivation in full.
"""
from pathlib import Path
import hashlib,json,re
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'S6_PAPER_V4'
ENV=re.compile(r'\\begin\{(maintheorem|theorem|lemma|proposition|corollary|definition|remark|cited|counterexample)\}')
REF=re.compile(r'\\(?:SeriesRef|SRef|cref|Cref|ref|eqref)\*?\{([^}]+)\}')
def catalog(path):
    text=path.read_text();items=[]
    for m in ENV.finditer(text):
        e=text.index('\\end{'+m[1]+'}',m.end())+len('\\end{'+m[1]+'}')
        statement=text[m.start():e]
        labels=re.findall(r'\\label\{([^}]+)\}',statement)
        if not labels:continue
        primary=re.search(r'\\StatementRecord\{([^}]+)\}',statement)
        sid=primary[1] if primary else labels[0]
        nextenv=ENV.search(text,e);limit=nextenv.start() if nextenv else len(text)
        gap=text[e:limit];heading=re.search(r'\\(?:section|subsection|part)\*?\{',gap)
        if heading:limit=e+heading.start();gap=text[e:limit]
        p=re.search(r'\\begin\{proof\}',gap);proof='';end=e
        if p:
            start=e+p.start();depth=0
            for t in re.finditer(r'\\(begin|end)\{proof\}',text[start:]):
                depth+=1 if t[1]=='begin' else -1
                if depth==0:end=start+t.end();proof=text[start:end];break
        items.append(dict(sid=sid,kind=m[1],labels=labels,owned_labels=re.findall(r'\\label\{([^}]+)\}',text[m.start():end]),statement=statement,proof=proof,line=text.count('\n',0,m.start())+1,endline=text.count('\n',0,end)+1))
    return text,items

def make():
    paths={p:OUT/'papers'/f'{p}.tex' for p in ['I','II','III','IV']};paths['V']=OUT/'S6_SERIES_PUBLISH_V.tex'
    cats={p:catalog(path) for p,path in paths.items()}
    bylabel={p:{l:i for i in its for l in i['owned_labels']} for p,(_,its) in cats.items()}
    tasks=[
      ('VG01','maps:src:E.1.5','Derive the integral covering-lattice and parity assertion for the order-four reduced finite surface, through the currently cited III lattice statement. Scope is this finite-surface parity step, with its hypotheses, covering degree and orientation.','III',['maps:src:D.1.4']),
      ('VG02','maps:src:E.2.1','Derive the root-line cohomology, pullback identification and direct-image/canonical-bundle steps now cited to published Paper I. Keep exact root charts, character residues, coarse degrees and all displayed cohomology consequences in this scope.','I',['inv:D1.1','inv:D1.2','fam:src:A.1.1']),
      ('VG03','maps:src:E.2.9','Derive the finite-cap quotient-map factorization and the framing-compatible zero-composite step using current published I16.6–16.7. Read the supplied target statement to confirm scope; do not infer a full theorem check from this scoped task.','I',['mapsI:src:A.1.3','mapsI:src:A.2.1']),
      ('VG04','maps:src:E.2.18','Derive the signed Picard-to-phase map from the current III relative-disc maps and V cusp marking, and its image in the universal quadratic group. Retain all orientation, basis, coefficient and inverse-map information; verify the local quadratic image and its global substitution.','III',['mapsIII:def:cyclic-cohomology-data','maps:src:D.1.6','maps:src:D.1.9']),
      ('VG05','pub:V4:cusp-specialization','Derive the complete new specialization lemma, including the integral cusp isomorphism, product-sheaf injection, finite covering cokernel and its quotient by global invariants. Recompute the finite cokernel by a newly written method.','III',['maps:src:D.1.2']),
    ]
    receipts=[]
    for key,label,scope,other,extra in tasks:
        target=bylabel['V'][label];d=ROOT/'scratch_checks/gates'/key;d.mkdir(parents=True,exist_ok=True)
        direct={l.strip() for g in REF.findall(target['statement']+'\n'+target['proof']) for l in g.split(',')}
        selected=[];seen=set()
        for l in sorted(direct):
            supplier=bylabel['V'].get(l)
            if supplier and supplier['sid']!=target['sid'] and supplier['sid'] not in seen:
                seen.add(supplier['sid']);selected.append(('V',supplier))
        for l in extra:
            supplier=bylabel[other][l];selected.append((other,supplier))
        # Basic datum and notation are necessary statement-level inputs.
        for l in ['def:V:resolved-product-data','def:V:whitehead-quadratic']:
            supplier=bylabel['V'].get(l)
            if supplier and supplier['sid'] not in seen and supplier['sid']!=target['sid']:
                seen.add(supplier['sid']);selected.append(('V',supplier))
        content='# '+key+' — gated target\n\n'+scope+'\n\n## Target statement\n\n```tex\n'+target['statement']+'\n```\n'
        for p,s in selected:
            content+='\n## Supplier '+p+' / '+s['sid']+'\n\n```tex\n'+s['statement']+'\n```\n'
        (d/'statement_packet.md').write_text(content)
        # This path is disclosed only after the root release, never to an unreleased checker.
        private=ROOT/'scratch_checks/gate_private';private.mkdir(exist_ok=True)
        (private/(key+'_printed.tex')).write_text(target['statement']+'\n'+target['proof'])
        receipts.append(dict(gate_id=key,statement_id=label,scope=scope,source_sha256=hashlib.sha256(cats['V'][0].encode()).hexdigest(),statement_sha256=hashlib.sha256(target['statement'].encode()).hexdigest(),proof_sha256=hashlib.sha256(target['proof'].encode()).hexdigest(),packet_sha256=hashlib.sha256(content.encode()).hexdigest(),source_lines=[target['line'],target['endline']],supplier_ids=[p+':'+s['sid'] for p,s in selected],state='statement packet prepared; printed proof withheld'))
    (OUT/'code/v_gate_packet_manifest.json').write_text(json.dumps(receipts,indent=2)+'\n')
    for r in receipts:print(r['gate_id'],r['statement_id'],r['source_lines'],len(r['supplier_ids']),'suppliers')
if __name__=='__main__':make()
