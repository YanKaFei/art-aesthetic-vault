#!/usr/bin/env python3
"""Rebuild machine-readable indexes from Markdown frontmatter."""
import json, os, re, collections
import yaml
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KB=os.path.join(ROOT,'50-knowledge-base')
OUT=os.path.join(KB,'00-navigation')
TYPES={'风格深度卡':'styles','媒介卡':'mediums','技法卡':'techniques','视觉元素':'elements',
       '叙事审美':'narratives','比较卡':'comparisons','复合风格':'composites',
       '参考图':'references','图像分析':'analyses','提示词卡':'prompts','方法':'methods','Motion Reference Card':'motions'}
def load():
    items=collections.defaultdict(list)
    for root,dirs,files in os.walk(KB):
        dirs[:]=[d for d in dirs if not d.startswith('.')]
        for fn in files:
            if not fn.endswith('.md') or fn.startswith('_'): continue
            p=os.path.join(root,fn); t=open(p,encoding='utf-8').read()
            m=re.match(r'^---\n(.*?)\n---\n',t,re.S)
            if not m: continue
            try: fm=yaml.safe_load(m.group(1)) or {}
            except Exception: continue
            ty=fm.get('type'); key=TYPES.get(ty)
            if not key: continue
            rel=os.path.relpath(p,ROOT)
            body=t[m.end():]
            items[key].append({'id':fm.get('id') or rel,'type':ty,'title':fm.get('name_zh') or fm.get('title') or fm.get('id') or fn[:-3],
                'title_en':fm.get('name_en'),'path':rel,'style_type':fm.get('style_type'),
                'style_id':fm.get('style_id'),'evidence':fm.get('evidence_level'),'status':fm.get('knowledge_status'),'research_depth':fm.get('research_depth'),'prompt_evidence':fm.get('prompt_evidence'),'evidence_review':fm.get('evidence_review'),
                'grade':fm.get('quality_grade'),'synonyms':fm.get('synonyms') or [],'relations':fm.get('relations') or [],
                'text':re.sub(r'\s+',' ',body)[:1200]})
    return items
def main():
    os.makedirs(OUT,exist_ok=True); items=load()
    stats={k:len(v) for k,v in items.items()}
    json.dump({'stats':stats,'items':items},open(os.path.join(OUT,'index.json'),'w'),ensure_ascii=False,indent=1)
    titles={'styles':'风格索引','mediums':'媒介索引','techniques':'技法索引','elements':'视觉元素索引',
            'narratives':'叙事需求索引','comparisons':'风格比较索引','composites':'复合风格索引',
            'references':'参考图索引','analyses':'图像分析索引','prompts':'提示词索引','methods':'方法索引','motions':'Motion Reference 索引'}
    for k,v in items.items():
        lines=[f'# {titles.get(k,k)}','',f'> 自动生成，共 {len(v)} 条。不要手改；运行 `python3 .repo/build_indexes.py` 重建。','']
        if k=='references':
            by=collections.defaultdict(list)
            for x in v: by[x.get('style_id') or '未分类'].append(x)
            for sid,rows in sorted(by.items()):
                lines+= [f'## {sid}（{len(rows)}）','']
                for x in sorted(rows,key=lambda y:y['path']): lines.append(f"- [[{x['id']}]] · {x['title']} — `{x['path']}`")
                lines.append('')
        else:
            for x in sorted(v,key=lambda y:(y.get('grade') or 'Z',y['title'])):
                extra=f" · {x['grade']}" if x.get('grade') else ''
                lines.append(f"- [[{x['id']}]] · **{x['title']}**{extra} — `{x['path']}`")
        open(os.path.join(OUT,titles.get(k,k)+'.md'),'w').write('\n'.join(lines)+'\n')
    # relation index
    rel=collections.Counter(); rows=[]
    for k,v in items.items():
        for x in v:
            for r in x.get('relations') or []:
                if isinstance(r,dict) and r.get('type'):
                    rel[r['type']]+=1; rows.append((r['type'],x['id'],r.get('target'),r.get('note','')))
    lines=['# 知识关系索引','',f'> 自动生成，共 {len(rows)} 条类型化关系。','','| 类型 | 数量 |','|---|---:|']
    for t,c in rel.most_common(): lines.append(f'| `{t}` | {c} |')
    lines+=['','## 明细','']
    for t,a,b,n in rows: lines.append(f"- `{t}` [[{a}]] → `{b}` — {n}")
    open(os.path.join(OUT,'知识关系索引.md'),'w').write('\n'.join(lines)+'\n')
    # term index
    terms=collections.defaultdict(set)
    for k,v in items.items():
        for x in v:
            for s in [x['title'],x.get('title_en')]+list(x.get('synonyms') or []):
                if s: terms[str(s)].add(x['id'])
    lines=['# 中英文术语索引','',f'> 自动生成，共 {len(terms)} 个词条。','']
    for t,ids in sorted(terms.items(),key=lambda kv:kv[0].lower()):
        lines.append(f"- **{t}** → " + ', '.join(f'[[{i}]]' for i in sorted(ids)))
    open(os.path.join(OUT,'中英文术语索引.md'),'w').write('\n'.join(lines)+'\n')
    # summary
    lines=['# Art Aesthetic Vault 2.0 · 知识地图','','> 自动生成的入口。先读这张，再按需进入。','','## 规模','']
    for k,c in stats.items(): lines.append(f'- {titles.get(k,k)}：**{c}**')
    lines+=['','## 入口','','- [[AI_KNOWLEDGE_GUIDE]]','- [[STYLE_TAXONOMY]]','- [[风格索引]]','- [[视觉元素索引]]','- [[叙事需求索引]]','- [[参考图索引]]','- [[图像分析索引]]','- [[提示词索引]]','- [[知识关系索引]]','- [[中英文术语索引]]','']
    open(os.path.join(OUT,'知识地图.md'),'w').write('\n'.join(lines)+'\n')
    print(json.dumps(stats,ensure_ascii=False,indent=1))
if __name__=='__main__': main()
