"""Lossless dictionary for the five geometric tables. Literal values and backward
references restore all fields and spacing without computing new entries.

Program: GPT-6.0 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from collections import Counter, defaultdict, deque
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parents[2]/'results'/'periodic_fans'
NAMES=['common_reconstruction','end_reconstruction_zero','end_reconstruction_one',
       'end_reconstruction_infinity','normal_reconstruction']
DECODER=json.JSONDecoder()
COUNTS=Counter();VALUES={};HEIGHT={};SCHEMAS=[];SCHEMA_IDS={}


def compact(value):return json.dumps(value,separators=(',',':'))


class Node:
    def __init__(self,text,start,end,children,keys):
        self.text=text;self.start=start;self.end=end;self.children=children;self.keys=keys
        self.raw=text[start:end];self.value=json.loads(self.raw)


def space(text,pos):
    while pos<len(text) and text[pos].isspace():pos+=1
    return pos


def parse(text,pos):
    pos=space(text,pos);start=pos;children=[];keys=None
    if text[pos] in '[{':
        opening=text[pos];closing=']' if opening=='[' else '}'
        keys=[] if opening=='{' else None
        pos=space(text,pos+1)
        while text[pos]!=closing:
            if keys is not None:
                key,pos=DECODER.raw_decode(text,pos);assert isinstance(key,str)
                keys.append(key);pos=space(text,pos);assert text[pos]==':'
                pos=space(text,pos+1)
            child,pos=parse(text,pos);children.append(child);pos=space(text,pos)
            if text[pos]==',':pos=space(text,pos+1)
            else:assert text[pos]==closing
        pos+=1
    else:_,pos=DECODER.raw_decode(text,pos)
    return Node(text,start,pos,children,keys),pos


def count(value):
    if isinstance(value,dict):
        h=1+max((count(child) for child in value.values()),default=0)
    elif isinstance(value,list):h=1+max((count(child) for child in value),default=0)
    else:
        assert not (isinstance(value,str) and value.startswith('@'))
        h=0
    key=compact(value);COUNTS[key]+=1;VALUES[key]=value;HEIGHT[key]=h
    return h


def schema(keys):
    keys=tuple(keys)
    if keys not in SCHEMA_IDS:
        SCHEMA_IDS[keys]=len(SCHEMAS);SCHEMAS.append(keys)
    return SCHEMA_IDS[keys]


def encode(value,ids,top=False):
    key=compact(value)
    if not top and key in ids:return '@'+str(ids[key])
    if isinstance(value,dict):return ['@D'+str(schema(value)),*[encode(v,ids) for v in value.values()]]
    if isinstance(value,list):return [encode(v,ids) for v in value]
    return value


def expand(value,definitions):
    if isinstance(value,str) and value.startswith('@'):
        i=int(value[1:]);assert 0<=i<len(definitions);return definitions[i]
    if isinstance(value,list):
        if value and isinstance(value[0],str) and value[0].startswith('@D'):
            keys=SCHEMAS[int(value[0][2:])];assert len(keys)==len(value)-1
            return dict(zip(keys,(expand(v,definitions) for v in value[1:])))
        return [expand(v,definitions) for v in value]
    return value


def layout(node):
    if compact(node.value)==node.raw:return None
    if not node.children:return ['S',node.raw]
    parts=[];pos=node.start
    for child in node.children:parts.append(node.text[pos:child.start]);pos=child.end
    parts.append(node.text[pos:node.end])
    overrides=[[i,form] for i,child in enumerate(node.children) if (form:=layout(child)) is not None]
    if node.keys is None and len(parts)>=3 and len(set(parts[1:-1]))==1:
        return ['A',[parts[0],parts[1],parts[-1]],overrides]
    return ['D',parts,overrides]


def render(value,form):
    if form is None:return compact(value)
    tag,parts,*rest=form
    if tag=='S':return parts
    overrides=dict(rest[0]);children=list(value.values()) if isinstance(value,dict) else value
    strings=[render(v,overrides.get(i)) for i,v in enumerate(children)]
    if tag=='A':return parts[0]+parts[1].join(strings)+parts[2]
    assert tag=='D' and len(parts)==len(strings)+1
    return ''.join(a+b for a,b in zip(parts,strings))+parts[-1]


def readable(value,indent=0):
    pad=' '*indent;s=compact(value)
    if len(s)<=650 or not isinstance(value,list):return pad+s
    return pad+'[\n'+',\n'.join(readable(child,indent+2) for child in value)+'\n'+pad+']'


def pack(value):
    if not isinstance(value,list):return value
    children=[pack(child) for child in value];output=[]
    for k,child in enumerate(value):
        best=children[k];size=len(compact(best))
        if isinstance(child,list) and 3<=len(child)<=32:
            for j in range(max(0,k-80),k):
                base=value[j]
                if not isinstance(base,list) or len(base)!=len(child):continue
                changes=[[i,children[k][i]] for i,v in enumerate(child) if v!=base[i]]
                proposal={'copy':[j,changes]};cost=len(compact(proposal))
                if cost<size:best=proposal;size=cost
        output.append(best)
    return output


def unpack(value):
    if not isinstance(value,list):return value
    output=[]
    for k,child in enumerate(value):
        if isinstance(child,dict):
            assert list(child)==['copy'];j,changes=child['copy'];assert 0<=j<k
            result=list(output[j]);assert len({i for i,v in changes})==len(changes)
            for i,v in changes:assert 0<=i<len(result);result[i]=unpack(v)
            output.append(result)
        else:output.append(unpack(child))
    return output


def main():
    roots={};sources={};formats={}
    for name in NAMES:
        text=(HERE/(name+'.json')).read_text()
        node,end=parse(text,0);assert not text[end:].strip()
        sources[name]=text;roots[name]=node.value;formats[name]=[layout(node),text[end:]]
        assert render(node.value,formats[name][0])+formats[name][1]==text
        count(node.value)
    keys=sorted((key for key,n in COUNTS.items() if n>=2 and (n-1)*len(key)>n*10+20),key=lambda key:(HEIGHT[key],key))
    ids={key:i for i,key in enumerate(keys)}
    definitions=[encode(VALUES[key],ids,True) for key in keys]
    root_values={name:encode(root,ids) for name,root in roots.items()}
    definition_text=''.join(compact([i,pack(value)])+'\n' for i,value in enumerate(definitions))
    root_texts={name:readable(pack(value))+'\n' for name,value in root_values.items()}
    decoded=[]
    for i,line in enumerate(definition_text.splitlines()):
        number,value=json.loads(line);assert number==i
        raw=expand(unpack(value),decoded);assert compact(raw)==keys[i];decoded.append(raw)
    schema_text=''.join(compact([i,list(keys)])+'\n' for i,keys in enumerate(SCHEMAS))
    format_text=''.join(compact([name,formats[name]])+'\n' for name in NAMES)
    outputs={HERE/('reconstruction_dictionary.jsonl'):definition_text,
             HERE/('reconstruction_schemas.jsonl'):schema_text,
             HERE/('reconstruction_formatting.jsonl'):format_text}
    for name,value in root_texts.items():
        assert render(expand(unpack(json.loads(value)),decoded),formats[name][0])+formats[name][1]==sources[name]
        outputs[HERE/(name+'_reading.txt')]=value
    for path,value in outputs.items():
        if '--verify-only' in sys.argv:assert path.read_text()==value
        else:path.write_text(value)
    print('All five complete mathematical JSON outputs reconstructed byte for byte, including every whitespace byte.')
    print('Schemas:',len(SCHEMAS),'literal field lists; definitions:',len(definitions),'repeated complete literal values.')
    print('Schema bytes:',len(schema_text.encode()),'; definition bytes:',len(definition_text.encode()),'; literal root bytes:',sum(len(v.encode()) for v in root_texts.values()),'; formatting bytes:',len(format_text.encode()))
    print('A local copy names a previously printed full row in the same ordered list and prints every changed literal field.')
    print('Every reference is backward; the decoder computes no mathematical field, matrix, invariant or numerical total.')


def decode_saved():
    global SCHEMAS
    schema_lines=(HERE/('reconstruction_schemas.jsonl')).read_text().splitlines()
    SCHEMAS=[]
    for i,line in enumerate(schema_lines):
        number,keys=json.loads(line);assert number==i;SCHEMAS.append(keys)
    decoded=[]
    for i,line in enumerate((HERE/('reconstruction_dictionary.jsonl')).read_text().splitlines()):
        number,value=json.loads(line);assert number==i
        decoded.append(expand(unpack(value),decoded))
    formats=dict(json.loads(line) for line in (HERE/('reconstruction_formatting.jsonl')).read_text().splitlines())
    for name in NAMES:
        value=json.loads((HERE/(name+'_reading.txt')).read_text())
        actual=render(expand(unpack(value),decoded),formats[name][0])+formats[name][1]
        assert actual.encode()==(HERE/(name+'.json')).read_bytes()
        print(name+': complete original bytes recovered from the saved literal reading form.')
    print('All five saved reading forms invert exactly; no mathematical field was recomputed.')


if __name__=='__main__':
    if '--decode-only' in sys.argv:decode_saved()
    else:main()
