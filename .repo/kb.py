#!/usr/bin/env python3
"""Lightweight CLI over the v2 knowledge index. Stdlib only."""
import json, os, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX=os.path.join(ROOT,'50-knowledge-base','00-navigation','index.json')
def load():
    if not os.path.exists(IDX): sys.exit('index missing: run python3 .repo/build_indexes.py')
    return json.load(open(IDX))
def score(q,x):
    q=q.lower(); s=0
    for f,w in [(x.get('title',''),6),(x.get('title_en') or '',4),(' '.join(x.get('synonyms') or []),4),(x.get('text',''),1)]:
        if q in f.lower(): s+=w*3
        for tok in q.split():
            if tok and tok in f.lower(): s+=w
    return s
def main():
    if len(sys.argv)<2: print(__doc__); return
    cmd=sys.argv[1]; d=load(); items=d['items']
    if cmd=='stats':
        print(json.dumps(d['stats'],ensure_ascii=False,indent=1)); return
    if cmd=='search':
        q=' '.join(sys.argv[2:]); rows=[]
        for k,v in items.items():
            for x in v:
                s=score(q,x)
                if s: rows.append((s,k,x))
        for s,k,x in sorted(rows,key=lambda r:-r[0])[:15]:
            print(f"{s:>4}  {x['id']:<42} {x['title']}  [{k}]")
        if not rows: print('NO RESULT. Try narrative/element terms, or read 14-narrative/05-elements.')
        return
    if cmd=='show':
        q=sys.argv[2]
        for k,v in items.items():
            for x in v:
                if x['id']==q or x['path']==q:
                    print(json.dumps({kk:vv for kk,vv in x.items() if kk!='text'},ensure_ascii=False,indent=1)); print('\nPATH:',x['path']); return
        sys.exit('not found')
    if cmd in ('narratives','elements','styles','references','analyses','prompts','methods','comparisons','composites','mediums'):
        for x in items.get(cmd,[]): print(f"{x['id']:<44} {x['title']}")
        return
    if cmd=='refs':
        sid=sys.argv[2]
        for x in items.get('references',[]):
            if x.get('style_id')==sid: print(f"{x['id']:<40} {x['title']}  {x['path']}")
        return
    if cmd=='route':
        q=' '.join(sys.argv[2:]).lower()
        print('L0 知识地图 → L1 叙事需求索引/视觉元素索引 → L2 候选 → L3 参考图 → L4 分析/提示词')
        for k in ('narratives','elements','styles'):
            hits=[x for x in items.get(k,[]) if score(q,x)>0]
            if hits: print(f'\n[{k}]'); [print(' -',x['id'],x['title']) for x in hits[:6]]
        return
    print(__doc__)
if __name__=='__main__': main()
