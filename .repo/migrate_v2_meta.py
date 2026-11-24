#!/usr/bin/env python3
"""Add v2 taxonomy metadata to style cards without touching body text."""
import json, os, re, subprocess, sys, collections
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS = os.path.join(ROOT, "10-movements")

REGIONAL = {
 "敦煌壁画","浮世绘","新版画","工笔重彩","水墨写意","青绿山水","宋代院体画",
 "日本水墨画（禅画）","韩国民画","波斯细密画","莫卧儿细密画","萨法维绘画",
 "西藏唐卡","大和绘","琳派","伊斯兰几何纹样","阿拉伯书法","原住民艺术",
}
MEDIUM = {"创作版画","宝丽来与胶片"}
TECHNIQUE = {"蓝晒法","湿版摄影","日式动画赛璐璐","90 年代复古动画"}
PHOTO_LANG = {"画意摄影","直接摄影","纪实摄影","街头摄影","时尚编辑摄影","超现实摄影"}
CINEMATIC = {"黑色电影"}
DESCRIPTIVE = {
 "赛博朋克","蒸汽朋克","柴油朋克","生物朋克","太阳朋克","废土风","梦核",
 "Y2K 千禧美学","蒸汽波","合成器浪潮","田园风","暗黑学院","哥特亚文化",
 "像素艺术","数字艺术",
}
VISUAL_LANG = {
 "极简主义设计","瑞士国际主义","孟菲斯设计","装饰艺术","光与空间运动",
 "欧普艺术","硬边绘画","色域绘画","抽象艺术",
}

def classify(name, cat):
    if cat == "手绘艺术风格":
        return "descriptive_style", "illustration"
    if name in REGIONAL:
        return "regional_tradition", "craft" if name in {"西藏唐卡","韩国民画","敦煌壁画"} else None
    if name in MEDIUM:
        return "medium", None
    if name in TECHNIQUE:
        return "technique", "animation" if "动画" in name else None
    if name in PHOTO_LANG:
        return "visual_language", "photography"
    if name in CINEMATIC:
        return "cinematic_style", None
    if name in DESCRIPTIVE:
        return "descriptive_style", "speculative" if name in {"赛博朋克","蒸汽朋克","柴油朋克","生物朋克","太阳朋克","废土风"} else "internet_aesthetic"
    if name in VISUAL_LANG:
        return "visual_language", "design" if name in {"极简主义设计","瑞士国际主义","孟菲斯设计","装饰艺术"} else None
    return "historical_movement", None

def main():
    data = json.loads(subprocess.check_output(
        [sys.executable, "artvault.py", "--json", "list"], cwd=os.path.join(ROOT, ".repo")))
    slug = {d["name_zh"]: d["slug"] for d in data}
    changed = skipped = 0
    counts = collections.Counter()
    rows = []
    for fn in sorted(os.listdir(CARDS)):
        if not fn.endswith(".md"):
            continue
        p = os.path.join(CARDS, fn)
        text = open(p, encoding="utf-8").read()
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not m:
            continue
        fm_text = m.group(1)
        fm = yaml.safe_load(fm_text) or {}
        name = fm.get("流派")
        cat = fm.get("分类")
        if name not in slug:
            print("NO SLUG", name)
            continue
        typ, subtype = classify(name, cat)
        counts[(typ, subtype)] += 1
        if "\nid:" in fm_text and "\nstyle_type:" in fm_text:
            skipped += 1
            continue
        syn = []
        if fm.get("别名"):
            syn.append(str(fm["别名"]))
        if fm.get("编号"):
            syn.append("手绘" + str(fm["编号"]))
        if fm.get("英文") and fm["英文"] not in syn:
            syn.append(str(fm["英文"]))
        lines = [f"id: style.{slug[name]}", f"style_type: {typ}"]
        if subtype:
            lines.append(f"style_subtype: {subtype}")
        lines += [
            "synonyms: " + json.dumps(syn, ensure_ascii=False),
            "knowledge_status: legacy-migrated",
            "evidence_level: E0",
            "updated: 2026-11-24",
        ]
        new_fm = re.sub(r"^(type: 流派)$", r"\1\n" + "\n".join(lines), fm_text, count=1, flags=re.M)
        if new_fm == fm_text:
            print("NO TYPE LINE", fn)
            continue
        open(p, "w", encoding="utf-8").write(text[:m.start(1)] + new_fm + text[m.end(1):])
        changed += 1
        rows.append((name, typ, subtype, syn))
    print(f"\nchanged={changed} skipped={skipped}")
    for k, v in counts.most_common():
        print(k, v)
    os.makedirs(os.path.join(ROOT, "reports"), exist_ok=True)
    json.dump({"counts": {f"{k[0]}|{k[1] or ''}": v for k, v in counts.items()},
               "rows": [{"name": r[0], "style_type": r[1], "subtype": r[2], "synonyms": r[3]} for r in rows]},
              open(os.path.join(ROOT, "reports", "style_type_map.json"), "w"),
              ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()
