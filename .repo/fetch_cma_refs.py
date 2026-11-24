#!/usr/bin/env python3
"""Fetch CC0 references from the Cleveland Museum of Art Open Access API."""
import concurrent.futures as cf, hashlib, json, os, subprocess, urllib.parse, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "99-attachments", "references-v2")
API = "https://openaccess-api.clevelandart.org/api/artworks/"

STYLES = {
 "baroque":        [("baroque", ["Painting", "Drawing"])],
 "impressionism":  [("impressionism", ["Painting", "Drawing"])],
 "ukiyo-e":        [("ukiyo-e", ["Print"]), ("Japanese print", ["Print"])],
 "art-nouveau":    [("art nouveau", ["Painting", "Print", "Drawing", "Decorative Art"])],
 "byzantine":      [("byzantine", ["Painting", "Textile", "Sculpture", "Manuscript"])],
 "ink-wash":       [("ink wash", ["Painting", "Drawing"]), ("Chinese landscape", ["Painting"])],
 "watercolor":     [("watercolor", ["Watercolor", "Drawing", "Painting"])],
 "arts-and-crafts": [("arts and crafts", ["Decorative Art", "Furniture", "Textile", "Print"])],
}
PRIORITY = ["Painting", "Watercolor", "Drawing", "Print", "Manuscript",
            "Textile", "Decorative Art", "Furniture", "Sculpture", "Photograph"]

def curl_json(url):
    for _ in range(3):
        p = subprocess.run(["curl", "-s", "--max-time", "30", url], capture_output=True, text=True)
        try:
            return json.loads(p.stdout)
        except Exception:
            pass
    return None

def search(q, types, limit=30):
    params = {"q": q, "cc0": "1", "has_image": "1", "limit": limit}
    d = curl_json(API + "?" + urllib.parse.urlencode(params)) or {}
    rows = d.get("data") or []
    out = []
    for r in rows:
        if r.get("share_license_status") != "CC0":
            continue
        if not (r.get("images") or {}).get("web"):
            continue
        if types and r.get("type") not in types:
            continue
        out.append(r)
    return out

def download(style, r):
    folder = os.path.join(OUT, style)
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, f"{r['id']}.jpg")
    if not os.path.exists(path) or os.path.getsize(path) < 5000:
        url = r["images"]["web"]["url"]
        p = subprocess.run(["curl", "-sL", "--max-time", "60", "-A", "ArtAestheticVault/2.0", "-o", path, url])
        if p.returncode != 0 or not os.path.exists(path) or os.path.getsize(path) < 5000:
            return None
    return path, hashlib.sha256(open(path, "rb").read()).hexdigest()

def pick(records, n=8):
    # cap 2 per artist, then round-robin by type
    buckets = {}
    for r in records:
        artist = (r.get("creators") or [{}])[0].get("description") if r.get("creators") else None
        key = (artist or (r.get("culture") or ["unknown"])[0]).lower()
        buckets.setdefault(key, []).append(r)
    chosen = []
    while len(chosen) < n and any(buckets.values()):
        for k in list(buckets):
            if not buckets[k]:
                buckets.pop(k); continue
            chosen.append(buckets[k].pop(0))
            if len(chosen) >= n:
                break
    # sort for display by type priority
    chosen.sort(key=lambda r: PRIORITY.index(r.get("type")) if r.get("type") in PRIORITY else 99)
    return chosen

def main():
    os.makedirs(OUT, exist_ok=True)
    for style, queries in STYLES.items():
        manifest_path = os.path.join(OUT, style, "manifest.json")
        if os.path.exists(manifest_path) and json.load(open(manifest_path)):
            print("SKIP", style); continue
        seen = set(); records = []
        for q, types in queries:
            for r in search(q, types, 40):
                if r["id"] in seen: continue
                seen.add(r["id"]); records.append(r)
        chosen = pick(records, 8)
        rows = []
        for r in chosen:
            got = download(style, r)
            if not got: continue
            path, h = got
            web = r["images"]["web"]
            artist = None
            if r.get("creators"):
                artist = r["creators"][0].get("description")
            rows.append({
                "object_id": r["id"],
                "accession_number": r.get("accession_number"),
                "title": r.get("title"),
                "artist": artist,
                "date": r.get("creation_date"),
                "type": r.get("type"),
                "technique": r.get("technique"),
                "department": r.get("department"),
                "culture": r.get("culture"),
                "credit_line": r.get("creditline"),
                "is_public_domain": True,
                "license": "CC0-1.0 (Cleveland Museum of Art Open Access)",
                "institution": "Cleveland Museum of Art",
                "source_url": r.get("url"),
                "image_url": web.get("url"),
                "image_variant": "web",
                "local_path": os.path.relpath(path, ROOT),
                "sha256": h,
                "width": int(web.get("width") or 0),
                "height": int(web.get("height") or 0),
            })
        json.dump(rows, open(manifest_path, "w"), ensure_ascii=False, indent=1)
        print(style, "saved", len(rows))

if __name__ == "__main__":
    main()
