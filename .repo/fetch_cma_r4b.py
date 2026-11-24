import json,os,subprocess,urllib.parse,hashlib
ROOT=os.getcwd(); OUT='99-attachments/references-r4'
API='https://openaccess-api.clevelandart.org/api/artworks/'
Q={'romanticism2':('romanticism',['Painting','Drawing'],8),'realism2':('realism',['Painting','Drawing'],8),'artnouveau2':('art nouveau',['Print','Drawing','Decorative Art'],8)}
for style,(q,types,n) in Q.items():
 d=os.path.join(OUT,style); os.makedirs(d,exist_ok=True)
 mf=os.path.join(d,'manifest.json')
 if os.path.exists(mf) and json.load(open(mf)): print('skip',style); continue
 url=API+'?'+urllib.parse.urlencode({'q':q,'cc0':'1','has_image':'1','limit':40})
 p=subprocess.run(['curl','-s','--max-time','30',url],capture_output=True,text=True)
 try: data=json.loads(p.stdout).get('data',[])
 except: data=[]
 rows=[]
 for r in data:
  if r.get('share_license_status')!='CC0' or r.get('type') not in types: continue
  web=(r.get('images') or {}).get('web')
  if not web: continue
  path=os.path.join(d,f"{r['id']}.jpg")
  if not os.path.exists(path) or os.path.getsize(path)<5000:
   p=subprocess.run(['curl','-sL','--max-time','60','-A','ArtAestheticVault/2.0','-o',path,web['url']])
   if p.returncode!=0 or not os.path.exists(path) or os.path.getsize(path)<5000: continue
  artist=(r.get('creators') or [{}])[0].get('description') if r.get('creators') else None
  rows.append({'object_id':r['id'],'title':r.get('title'),'artist':artist,'date':r.get('creation_date'),'type':r.get('type'),
   'technique':r.get('technique'),'institution':'Cleveland Museum of Art','license':'CC0-1.0 (Cleveland Museum of Art Open Access)',
   'source_url':r.get('url'),'image_url':web['url'],'local_path':path,'sha256':hashlib.sha256(open(path,'rb').read()).hexdigest(),
   'width':int(web.get('width') or 0),'height':int(web.get('height') or 0)})
  if len(rows)>=n: break
 json.dump(rows,open(mf,'w'),ensure_ascii=False,indent=1); print(style,len(rows))
