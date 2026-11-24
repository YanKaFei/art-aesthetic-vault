#!/usr/bin/env python3
"""Fetch additional CC0 CMA references for R4, excluding existing object IDs."""
import concurrent.futures as cf, hashlib, json, os, subprocess, urllib.parse
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,'99-attachments','references-r4')
API='https://openaccess-api.clevelandart.org/api/artworks/'
STYLES={
 'surrealism':[('surrealism',['Painting','Drawing','Print','Photograph'],6)],
 'collage':[('collage',['Drawing','Print','Photograph','Painting'],8)],
 'papercut':[('paper cut',['Drawing','Print','Decorative Art'],8)],
 'comic':[('comic',['Print','Drawing'],8)],
 'baroque2':[('baroque',['Painting','Drawing'],8)],
 'impressionism2':[('impressionism',['Painting','Drawing'],8)],
 'watercolor2':[('watercolor',['Watercolor','Drawing','Painting'],8)],
 'ukiyo2':[('Hiroshige',['Print'],4),('Hokusai',['Print'],4)],
 'byzantine2':[('Byzantine icon',['Painting'],4)],
 'artnouveau2':[('art nouveau',['Print','Drawing','Decorative Art'],4)],
}
def curl_json(url):
 for _ in range(3):
  p=subprocess.run(['curl','-s','--max-time','30',url],capture_output=True,text=True)
  try: return json.loads(p.stdout)
  except: pass
 return None
def search(q,types,limit=40):
 d=curl_json(API+'?'+urllib.parse.urlencode({'q':q,'cc0':'1','has_image':'1','limit':limit})) or {}
 out=[]
 for r in d.get('data') or []:
  if r.get('share_license_status')!='CC0': continue
  if not (r.get('images') or {}).get('web'): continue
  if types and r.get('type') not in types: continue
  out.append(r)
 return out
def download(style,r):
 folder=os.path.join(OUT,style); os.makedirs(folder,exist_ok=True)
 path=os.path.join(folder,f"{r['id']}.jpg")
 if not os.path.exists(path) or os.path.getsize(path)<5000:
  url=r['images']['web']['url']
  p=subprocess.run(['curl','-sL','--max-time','60','-A','ArtAestheticVault/2.0','-o',path,url])
  if p.returncode!=0 or not os.path.exists(path) or os.path.getsize(path)<5000: return None
 return path,hashlib.sha256(open(path,'rb').read()).hexdigest()
def main():
 existing=set()
 for mf in __import__('glob').glob(os.path.join(ROOT,'99-attachments','references-v2','*','manifest.json')):
  for r in json.load(open(mf)): existing.add(str(r['object_id']))
 for style,queries in STYLES.items():
  mf=os.path.join(OUT,style,'manifest.json')
  if os.path.exists(mf) and json.load(open(mf)): print('SKIP',style); continue
  seen=set(); recs=[]
  for q,types,n in queries:
   for r in search(q,types,40):
    if str(r['id']) in seen or str(r['id']) in existing: continue
    seen.add(str(r['id'])); recs.append(r)
  # cap per artist, variety
  buckets={}
  for r in recs:
   artist=((r.get('creators') or [{}])[0].get('description') or 'unknown').lower()
   buckets.setdefault(artist,[]).append(r)
  chosen=[]
  while len(chosen)<8 and any(buckets.values()):
   for k in list(buckets):
    if not buckets[k]: buckets.pop(k); continue
    chosen.append(buckets[k].pop(0))
    if len(chosen)>=8: break
  rows=[]
  for r in chosen:
   got=download(style,r)
   if not got: continue
   path,h=got; web=r['images']['web']; artist=None
   if r.get('creators'): artist=r['creators'][0].get('description')
   rows.append({'object_id':r['id'],'accession_number':r.get('accession_number'),'title':r.get('title'),'artist':artist,
    'date':r.get('creation_date'),'type':r.get('type'),'technique':r.get('technique'),'department':r.get('department'),
    'culture':r.get('culture'),'credit_line':r.get('creditline'),'is_public_domain':True,
    'license':'CC0-1.0 (Cleveland Museum of Art Open Access)','institution':'Cleveland Museum of Art',
    'source_url':r.get('url'),'image_url':web.get('url'),'image_variant':'web','local_path':os.path.relpath(path,ROOT),
    'sha256':h,'width':int(web.get('width') or 0),'height':int(web.get('height') or 0)})
  json.dump(rows,open(mf,'w'),ensure_ascii=False,indent=1); print(style,len(rows))
if __name__=='__main__': main()
