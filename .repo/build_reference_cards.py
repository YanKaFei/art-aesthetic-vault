#!/usr/bin/env python3
"""Build Reference Cards + measured-only Image Analysis Cards from manifests."""
import colorsys, glob, json, os, re, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REFS = os.path.join(ROOT, "50-knowledge-base", "11-references")
ANAL = os.path.join(ROOT, "50-knowledge-base", "12-image-analysis")
SRC = os.path.join(ROOT, "99-attachments", "references-v2")

STYLE_ID = {
 "baroque": "style.baroque", "impressionism": "style.impressionism",
 "ukiyo-e": "style.ukiyo-e", "art-nouveau": "style.art-nouveau",
 "byzantine": "style.byzantine", "ink-wash": "medium.ink-wash",
 "watercolor": "medium.watercolor", "arts-and-crafts": "style.arts-and-crafts",
}
STYLE_ZH = {
 "baroque": "巴洛克", "impressionism": "印象派", "ukiyo-e": "浮世绘",
 "art-nouveau": "新艺术运动", "byzantine": "拜占庭艺术", "ink-wash": "水墨",
 "watercolor": "水彩", "arts-and-crafts": "工艺美术运动",
}

def measure(path):
    im = Image.open(path).convert("RGB")
    w, h = im.size
    small = im.resize((160, max(1, int(160 * h / w))))
    px = list(small.getdata())
    n = len(px)
    lum = [0.2126*r + 0.7152*g + 0.0722*b for r, g, b in px]
    mean = sum(lum) / n
    rms = (sum((x-mean)**2 for x in lum) / n) ** 0.5
    sats = []
    for r, g, b in px:
        mx, mn = max(r, g, b), min(r, g, b)
        sats.append(0 if mx == 0 else (mx-mn)/mx)
    mean_sat = sum(sats)/n
    shadows = sum(1 for x in lum if x < 64)/n
    mids = sum(1 for x in lum if 64 <= x < 192)/n
    highs = sum(1 for x in lum if x >= 192)/n
    q = small.quantize(colors=6, method=Image.MEDIANCUT).convert("RGB")
    counts = {}
    for p in q.getdata():
        counts[p] = counts.get(p, 0) + 1
    palette = [("#%02X%02X%02X" % p, round(c/n*100, 1)) for p, c in sorted(counts.items(), key=lambda kv: -kv[1])[:6]]
    return dict(width=w, height=h, aspect=round(w/h, 3), mean_luma=round(mean, 1),
                rms_contrast=round(rms, 1), mean_saturation=round(mean_sat, 3),
                shadow_pct=round(shadows*100, 1), mid_pct=round(mids*100, 1),
                highlight_pct=round(highs*100, 1), palette=palette)

def main():
    os.makedirs(REFS, exist_ok=True); os.makedirs(ANAL, exist_ok=True)
    for style_dir in sorted(glob.glob(os.path.join(SRC, "*"))):
        style = os.path.basename(style_dir)
        mf = os.path.join(style_dir, "manifest.json")
        if not os.path.exists(mf): continue
        rows = json.load(open(mf))
        if not rows: continue
        sid = STYLE_ID.get(style, "style." + style)
        zh = STYLE_ZH.get(style, style)
        rdir = os.path.join(REFS, style); adir = os.path.join(ANAL, style)
        os.makedirs(rdir, exist_ok=True); os.makedirs(adir, exist_ok=True)
        for i, r in enumerate(rows, 1):
            path = os.path.join(ROOT, r["local_path"])
            if not os.path.exists(path): continue
            m = measure(path)
            r.update({k: m[k] for k in ("width", "height", "aspect", "mean_luma", "rms_contrast", "mean_saturation", "shadow_pct", "mid_pct", "highlight_pct", "palette")})
            rid = f"ref.{style}.{r['object_id']}"
            aid = f"analysis.{style}.{r['object_id']}"
            rel_img = os.path.relpath(path, ROOT)
            ref_md = f"""---
type: 参考图
id: {rid}
style_id: {sid}
style_zh: {zh}
object_id: {r['object_id']}
institution: "{r['institution']}"
title: "{r['title']}"
artist: "{r.get('artist') or ''}"
date: "{r.get('date') or ''}"
medium: "{r.get('technique') or r.get('medium') or ''}"
license: "{r['license']}"
source_url: "{r['source_url']}"
image_url: "{r['image_url']}"
local_path: "{rel_img}"
sha256: "{r['sha256']}"
width: {r['width']}
height: {r['height']}
analysis_id: "{aid}"
evidence_status: metadata-verified
visual_status: pending
updated: 2026-11-24
---

# {r['title']}

![[{rel_img}]]

| 项 | 值 |
|---|---|
| 机构 | {r['institution']} |
| 作者 | {r.get('artist') or '佚名'} |
| 年代 | {r.get('date') or '—'} |
| 类型/技法 | {r.get('type') or ''} · {r.get('technique') or ''} |
| 尺寸 | {r['width']} × {r['height']} px |
| 许可 | **{r['license']}** |
| 来源 | {r['source_url']} |
| 原图 | {r['image_url']} |
| SHA-256 | `{r['sha256'][:16]}…` |

## 为什么收进「{zh}」

- 入选依据：馆藏元数据中的 `q={style}` 匹配 + 类型/年代筛选 + 作者去重；
- 这是一张**风格样本**，不是该风格的唯一代表；
- 它是否真的支持本库总结的视觉规律，要等逐图分析（见 `{aid}`）。

> [!warning] 证据状态
> 元数据已核对（作者/年代/许可/来源），但**视觉分析尚未完成**。
> 在 `visual_status` 变为 `observed` 之前，不要把这张图当作已证明的视觉证据。

## 关联

- 风格：`{sid}`
- 图像分析：[[{aid}]]
"""
            open(os.path.join(rdir, f"{r['object_id']}.md"), "w", encoding="utf-8").write(ref_md)
            pal = " ".join(f"`{c}` {p}%" for c, p in m["palette"])
            ana_md = f"""---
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

# {r['title']} · 测量

![[{rel_img}]]

> [!warning] 这不是完整的视觉分析
> 本页只有 **MEASURED（算法测量）**。主体、笔触方向、光源位置、空间关系等
> **OBSERVED** 字段尚未填写；在看到原图并逐项记录之前，不得把它当成已分析。

## MEASURED（可复算）

| 指标 | 值 |
|---|---|
| 尺寸 | {m['width']} × {m['height']} px（{m['aspect']}:1） |
| 平均明度 | {m['mean_luma']} / 255 |
| RMS 对比度 | {m['rms_contrast']} |
| 平均饱和度 | {m['mean_saturation']} |
| 暗部面积（<64） | {m['shadow_pct']}% |
| 中间调（64–192） | {m['mid_pct']}% |
| 高光（≥192） | {m['highlight_pct']}% |
| 主色（量化） | {pal} |

> 测量方法：缩放到 160px 长边，sRGB 亮度 `0.2126R+0.7152G+0.0722B`；
> 饱和度 `(max-min)/max`；主色用 PIL median-cut 量化 6 色。
> 这些数字只描述像素分布，不解释风格。

## OBSERVED（待填）

- 主体：
- 环境：
- 光源位置/方向：
- 笔触/材质：
- 构图/空间：
- 文字/签名：

## INFERRED（待填）

## INTERPRETED（待填）

## DESIGNED（待填）

## 关联

- 参考图：[[{rid}]]
- 风格：`{sid}`
"""
            open(os.path.join(adir, f"{r['object_id']}.md"), "w", encoding="utf-8").write(ana_md)
        json.dump(rows, open(mf, "w"), ensure_ascii=False, indent=1)
        # contact sheet
        files = [os.path.join(ROOT, r["local_path"]) for r in rows if os.path.exists(os.path.join(ROOT, r["local_path"]))]
        if files:
            cols, rows_n = 4, 2; tw, th, pad = 420, 420, 36
            sheet = Image.new("RGB", (cols*tw, rows_n*(th+pad)), (245,242,235))
            d = ImageDraw.Draw(sheet); font = ImageFont.load_default()
            for i, f in enumerate(files[:8]):
                im = Image.open(f).convert("RGB"); im.thumbnail((tw-16, th-16))
                x = (i%cols)*tw + (tw-im.width)//2; y = (i//cols)*(th+pad) + pad + (th-im.height)//2
                sheet.paste(im, (x, y))
                d.text(((i%cols)*tw+8, (i//cols)*(th+pad)+8), f"{i+1}. {os.path.basename(f)}", fill=(30,30,30), font=font)
            sheet.save(os.path.join(style_dir, "contact-sheet.jpg"), quality=88)
        print(style, len(rows))

if __name__ == "__main__":
    main()
