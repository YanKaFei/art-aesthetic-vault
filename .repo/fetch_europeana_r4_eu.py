#!/usr/bin/env python3
"""Fetch openly licensed Europeana images for R4 gap styles."""
import hashlib, json, os, subprocess, urllib.parse, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,'99-attachments','references-r4')
API='https://api.europeana.eu/record/v2/search.json'
STYLES={
 'surrealism-eu':('surrealism',6),
 'collage-eu':('collage',6),
 'papercut-eu':('papercut',6),
 'comic-eu':('comic strip',6),
}
OK={'http://creativecommons.org/publicdomain/zero/1.0/','http://creativecommons.org/publicdomain/mark/1.0/',
    'http://creativecommons.org/licenses/by/4.0/','http://creativecommons.org/licenses/by-sa/4.0/'}
def get(url,out=None):
 for _ in range(3):
  cmd=['curl','-sL','--max-time','45','-A','ArtAestheticVault/2.0']
  if out: cmd+=['-o',out]
  cmd.append(url)
  p=subprocess.run(cmd,capture_output=True)
  if p.returncode==0 and (not out or os.path.exists(out)): return p
 return None
def main():
 os.makedirs(OUT,exist_ok=True)
 for style,(q,n) in STYLES.items():
  mf=os.path.join(OUT,style,'manifest.json')
  if os.path.exists(mf) and json.load(open(mf)): print('SKIP',style); continue
  url=API+'?'+urllib.parse.urlencode({'wskey':'api2demo','query':q,'rows':40,'media':'true','qf':'TYPE:IMAGE','reusability':'open'})
  p=get(url)
  if not p: print('NO JSON',style); continue
  try: d=json.loads(p.stdout)
  except Exception as e: print('BAD JSON',style,e); continue
  os.makedirs(os.path.join(OUT,style),exist_ok=True)
  rows=[]; seen=set()
  for it in d.get('items',[]):
   rights=(it.get('rights') or [''])[0]
   if rights not in OK: continue
   u=(it.get('edmIsShownBy') or [''])[0]
   if not u or u in seen: continue
   seen.add(u)
   oid=hashlib.sha1(u.encode()).hexdigest()[:12]
   path=os.path.join(OUT,style,f'{oid}.jpg')
   if not os.path.exists(path) or os.path.getsize(path)<5000:
    r=get(u,path)
    if not r: continue
    # verify image
    f=subprocess.run(['file','--mime-type','-b',path],capture_output=True,text=True).stdout.strip()
    if not f.startswith('image/'):
     try: os.remove(path)
     except: pass
     continue
   h=hashlib.sha256(open(path,'rb').read()).hexdigest()
   rows.append({'object_id':oid,'title':(it.get('title') or [''])[0],'artist':(it.get('dcCreator') or [''])[0],
    'date':(it.get('year') or [''])[0] if isinstance(it.get('year'),list) else it.get('year',''),
    'type':(it.get('type') or ''),'rights':rights,'institution':(it.get('dataProvider') or [''])[0],
    'source_url':(it.get('edmIsShownAt') or [''])[0],'image_url':u,'license':rights,
    'local_path':os.path.relpath(path,ROOT),'sha256':h})
   if len(rows)>=n: break
  json.dump(rows,open(mf,'w'),ensure_ascii=False,indent=1)
  print(style,len(rows))
if __name__=='__main__': main()
