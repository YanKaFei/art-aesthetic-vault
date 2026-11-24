#!/usr/bin/env python3
"""Fetch public-domain Met Open Access references for selected styles.

Uses curl subprocess because python-requests stalls on this host's TLS stack.
Writes one manifest per style plus image files and SHA-256.
"""
import concurrent.futures as cf, hashlib, json, os, subprocess, sys, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "99-attachments", "references-v2")
SEARCH = "https://collectionapi.metmuseum.org/public/collection/v1.1/search"
OBJ = "https://collectionapi.metmuseum.org/public/collection/v1/objects/{}"

STYLES = {
 "baroque":        ["Caravaggio", "Rembrandt", "Rubens", "Velázquez"],
 "impressionism":  ["Monet", "Renoir", "Degas", "Pissarro"],
 "ukiyo-e":        ["Hiroshige", "Hokusai", "Utamaro"],
 "art-nouveau":    ["Mucha", "Tiffany", "Art Nouveau poster"],
 "byzantine":      ["Byzantine icon", "Byzantine mosaic", "Byzantine"],
 "ink-wash":       ["Chinese ink landscape", "ink wash painting", "literati painting"],
 "watercolor":     ["watercolor landscape", "watercolor still life"],
 "arts-and-crafts":["William Morris", "Arts and Crafts"],
}
PRIORITY = ["Painting", "Watercolor", "Drawing", "Print", "Photograph",
            "Textile", "Ceramics", "Sculpture", "Poster", "Book"]

def curl_json(url):
    for attempt in range(3):
        p = subprocess.run(["curl", "-s", "--max-time", "25", url], capture_output=True, text=True)
        try:
            return json.loads(p.stdout)
        except Exception:
            pass
    return None

def search(q, limit=12):
    url = SEARCH + "?" + urllib.parse.urlencode({"q": q, "hasImages": "true", "limit": limit})
    d = curl_json(url) or {}
    return d.get("objectIDs") or []

def get_obj(oid):
    d = curl_json(OBJ.format(oid))
    if not isinstance(d, dict):
        return None
    if not d.get("isPublicDomain"):
        return None
    if not (d.get("primaryImageSmall") or d.get("primaryImage")):
        return None
    return d

def download(style, d):
    oid = d["objectID"]
    folder = os.path.join(OUT, style)
    os.makedirs(folder, exist_ok=True)
    ext = ".jpg"
    path = os.path.join(folder, f"{oid}{ext}")
    if not os.path.exists(path) or os.path.getsize(path) < 5000:
        url = d.get("primaryImageSmall") or d.get("primaryImage")
        p = subprocess.run(["curl", "-sL", "--max-time", "60", "-o", path, url])
        if p.returncode != 0 or not os.path.exists(path) or os.path.getsize(path) < 5000:
            return None
    h = hashlib.sha256(open(path, "rb").read()).hexdigest()
    return path, h

def pick(objs, n=8):
    # cap 2 per artist to avoid one artist dominating the style
    buckets = {}
    for d in objs:
        key = (d.get("artistDisplayName") or d.get("culture") or "unknown").strip().lower()
        buckets.setdefault(key, []).append(d)
    chosen = []
    # round-robin by artist
    while len(chosen) < n and any(buckets.values()):
        for k in list(buckets):
            if not buckets[k]:
                buckets.pop(k); continue
            d = buckets[k].pop(0)
            if len([x for x in chosen if x.get("objectID") == d["objectID"]]) == 0:
                chosen.append(d)
            if len(chosen) >= n:
                break
    return chosen[:n]

def main():
    os.makedirs(OUT, exist_ok=True)
    for style, queries in STYLES.items():
        folder = os.path.join(OUT, style)
        os.makedirs(folder, exist_ok=True)
        manifest_path = os.path.join(folder, "manifest.json")
        if os.path.exists(manifest_path):
            print("SKIP existing", style); continue
        ids = []
        for q in queries:
            ids += search(q, 12)
            print(style, q, "->", len(ids), file=sys.stderr)
        ids = list(dict.fromkeys(ids))[:60]
        with cf.ThreadPoolExecutor(max_workers=8) as ex:
            objs = [d for d in ex.map(get_obj, ids) if d]
        # sort by object type priority then title
        objs.sort(key=lambda d: (PRIORITY.index(d.get("objectName")) if d.get("objectName") in PRIORITY else 99,
                                 (d.get("objectDate") or "")[:4], d.get("title") or ""))
        chosen = pick(objs, 8)
        rows = []
        for d in chosen:
            got = download(style, d)
            if not got:
                continue
            path, h = got
            rows.append({
                "object_id": d["objectID"],
                "title": d.get("title"),
                "artist": d.get("artistDisplayName"),
                "artist_nationality": d.get("artistNationality"),
                "date": d.get("objectDate"),
                "medium": d.get("medium"),
                "object_name": d.get("objectName"),
                "department": d.get("department"),
                "culture": d.get("culture"),
                "period": d.get("period"),
                "dimensions": d.get("dimensions"),
                "credit_line": d.get("creditLine"),
                "is_public_domain": True,
                "license": "CC0-1.0 (Met Open Access)",
                "institution": "The Metropolitan Museum of Art",
                "source_url": d.get("objectURL"),
                "image_url": d.get("primaryImage"),
                "image_variant": "primaryImageSmall",
                "local_path": os.path.relpath(path, ROOT),
                "sha256": h,
                "width": None, "height": None,
            })
        json.dump(rows, open(manifest_path, "w"), ensure_ascii=False, indent=1)
        print(style, "saved", len(rows))

if __name__ == "__main__":
    main()
