import glob,json,os
from PIL import Image,ImageDraw,ImageFont
ROOT=os.getcwd(); SRC='99-attachments/references-r4'
MAP={'baroque2':('style.baroque','巴洛克','baroque'),'impressionism2':('style.impressionism','印象派','impressionism'),'watercolor2':('medium.watercolor','水彩','watercolor'),'ukiyo2':('style.ukiyo-e','浮世绘','ukiyo-e'),'byzantine2':('style.byzantine','拜占庭','byzantine'),'artnouveau2':('style.art-nouveau','新艺术运动','art-nouveau'),'surrealism':('style.surrealism','超现实主义','surrealism'),'surrealism-eu':('style.surrealism','超现实主义','surrealism'),'collage':('medium.collage','拼贴','collage'),'collage-eu':('medium.collage','拼贴','collage'),'papercut':('medium.papercut','剪纸','papercut'),'comic':('technique.comic-line','漫画线描','comic'),'3d-studio':('technique.three-render-two','三渲二（3D 邻近）','3d-studio'),'cutout-animation':('technique.papercut-animation','剪纸/切纸动画','cutout-animation'),'romanticism2':('style.romanticism','浪漫主义','romanticism'),'realism2':('style.realism','现实主义','realism')}
for mf in glob.glob(f'{SRC}/*/manifest.json'):
 rows=json.load(open(mf)); d=os.path.dirname(mf); key=os.path.basename(d)
 if key not in MAP: continue
 sid,zh,target=MAP[key]; rd=f'50-knowledge-base/11-references/{target}'; ad=f'50-knowledge-base/12-image-analysis/{target}'
 os.makedirs(rd,exist_ok=True); os.makedirs(ad,exist_ok=True)
 for r in rows:
  oid=str(r['object_id']); path=os.path.join(ROOT,r['local_path'])
  if not os.path.exists(path): continue
  try: w,h=Image.open(path).size
  except: continue
  rid=f'ref.r4.{key}.{oid}'; aid=f'analysis.r4.{key}.{oid}'; role='adjacent' if key=='3d-studio' else 'representative'
  note='3D stylized open movie still; adjacent to 3R2, not proof of 3R2' if key=='3d-studio' else 'R4 new reference; rights verified; visual analysis pending'
  lic=r.get('license') or r.get('rights','')
  open(f'{rd}/r4-{key}-{oid}.md','w').write(f'''---
type: 参考图
id: {rid}
style_id: {sid}
style_zh: {zh}
object_id: {oid}
institution: "{r.get('institution','')}"
title: "{r.get('title','')}"
artist: "{r.get('artist') or ''}"
date: "{r.get('date') or ''}"
license: "{lic}"
source_url: "{r.get('source_url','')}"
image_url: "{r.get('image_url','')}"
local_path: "{r['local_path']}"
sha256: "{r.get('sha256','')}"
width: {w}
height: {h}
analysis_id: "{aid}"
evidence_status: metadata-verified
reference_role: {role}
representativeness: medium
primary_style: {sid}
secondary_styles: []
audit_note: "{note}"
visual_status: pending
updated: 2026-11-24
relations:
  - type: {'SIMILAR_TO' if role=='adjacent' else 'EXEMPLIFIED_BY'}
    target: {sid}
    note: "{note}"
---

# {r.get('title','')}

![[{r['local_path']}]]

| 项 | 值 |
|---|---|
| 机构 | {r.get('institution','')} |
| 作者 | {r.get('artist') or '佚名'} |
| 年代 | {r.get('date') or '—'} |
| 许可 | **{lic}** |
| 来源 | {r.get('source_url','')} |

## 关联

- 图像分析：[[{aid}]]
''')
  open(f'{ad}/r4-{key}-{oid}.md','w').write(f'''---
type: 图像分析
id: {aid}
reference_id: "{rid}"
style_id: {sid}
analysis_level: measured-only
observed_status: pending
inferred_status: pending
interpreted_status: pending
designed_status: pending
updated: 2026-11-24
---

# {r.get('title','')} · 测量

![[{r['local_path']}]]

> 只有测量，尚未 OBSERVED。不得当作视觉证据。

## MEASURED

- 尺寸：{w} × {h} px
- 许可：{lic}
- 来源：{r.get('source_url','')}

## OBSERVED（待填）

## 关联

- 参考图：[[{rid}]]
''')
 files=sorted([os.path.join(ROOT,r['local_path']) for r in rows if os.path.exists(os.path.join(ROOT,r['local_path']))])
 if not files: continue
 cols=4; rn=2; tw=420; th=420; pad=36
 sh=Image.new('RGB',(cols*tw,rn*(th+pad)),(245,242,235)); dr=ImageDraw.Draw(sh); font=ImageFont.load_default()
 for i,f in enumerate(files[:8]):
  im=Image.open(f).convert('RGB'); im.thumbnail((tw-16,th-16))
  x=(i%cols)*tw+(tw-im.width)//2; y=(i//cols)*(th+pad)+pad+(th-im.height)//2
  sh.paste(im,(x,y)); dr.text(((i%cols)*tw+8,(i//cols)*(th+pad)+8),f"{i+1}. {os.path.basename(f)}",fill=(30,30,30),font=font)
 sh.save(os.path.join(d,'contact-sheet.jpg'),quality=88)
 print(key,len(files))
