import json,re,urllib.request,urllib.parse,ipaddress,socket,os
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
from html.parser import HTMLParser
ROOT=Path(__file__).resolve().parent
class Extract(HTMLParser):
 def __init__(self):super().__init__();self.active=False;self.scripts=[];self.buf=''
 def handle_starttag(self,tag,attrs):
  if tag=='script' and dict(attrs).get('type','').lower()=='application/ld+json':self.active=True;self.buf=''
 def handle_data(self,data):
  if self.active:self.buf+=data
 def handle_endtag(self,tag):
  if tag=='script' and self.active:self.scripts.append(self.buf);self.active=False

def find_recipe(obj):
 if isinstance(obj,list):
  for x in obj:
   y=find_recipe(x)
   if y:return y
 if isinstance(obj,dict):
  t=obj.get('@type',[]);t=[t] if isinstance(t,str) else t
  if 'Recipe' in t:return obj
  for k in ('@graph','mainEntity','itemListElement'):
   if k in obj:
    y=find_recipe(obj[k])
    if y:return y
 return None

def clean_steps(x):
 if isinstance(x,str):return [x]
 if isinstance(x,list):return sum((clean_steps(y) for y in x),[])
 if isinstance(x,dict):return clean_steps(x.get('text') or x.get('itemListElement') or x.get('name') or '')
 return []
class Handler(SimpleHTTPRequestHandler):
 def __init__(self,*a,**kw):super().__init__(*a,directory=str(ROOT),**kw)
 def respond(self,code,data):
  b=json.dumps(data).encode();self.send_response(code);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
 def do_POST(self):
  if self.path!='/api/import':return self.respond(404,{'error':'Not found'})
  try:
   n=int(self.headers.get('Content-Length','0'))
   if n>5000:return self.respond(413,{'error':'Request too large'})
   url=json.loads(self.rfile.read(n)).get('url','');u=urllib.parse.urlparse(url)
   if u.scheme!='https' or not u.hostname or u.username or u.password:return self.respond(400,{'error':'Use a public HTTPS recipe URL.'})
   def public(host):
    for a in socket.getaddrinfo(host,443,type=socket.SOCK_STREAM):
     if not ipaddress.ip_address(a[4][0]).is_global:return False
    return True
   if not public(u.hostname):return self.respond(400,{'error':'Private addresses are not allowed.'})
   class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):raise ValueError('Redirects are not supported for security.')
   req=urllib.request.Request(url,headers={'User-Agent':'PrepAndPlatePersonalRecipeImporter/1.0','Accept':'text/html'})
   with urllib.request.build_opener(NoRedirect()).open(req,timeout=10) as r:
    if 'text/html' not in r.headers.get('Content-Type',''):raise ValueError('Not an HTML page')
    html=r.read(1200000).decode('utf-8','replace')
   parser=Extract();parser.feed(html)
   recipe=None
   for script in parser.scripts:
    try:recipe=find_recipe(json.loads(script))
    except (ValueError,TypeError):continue
    if recipe:break
   if not recipe:return self.respond(422,{'error':'No structured recipe found. Try another recipe page or add it manually.'})
   img=recipe.get('image','');img=img[0] if isinstance(img,list) and img else img;img=img.get('url','') if isinstance(img,dict) else img
   yield_text=str(recipe.get('recipeYield','1'));match=re.search(r'\d+',yield_text);servings=int(match.group()) if match else 1
   nutrition=recipe.get('nutrition') or {}
   return self.respond(200,{'recipe':{'id':'web-'+str(abs(hash(url))),'name':str(recipe.get('name','Imported recipe')),'image':img,'category':str(recipe.get('recipeCategory','Imported')),'source':url,'servings':max(1,min(100,servings)),'ingredients':[str(v) for v in recipe.get('recipeIngredient',[])],'steps':clean_steps(recipe.get('recipeInstructions',[])),'calories':str(nutrition.get('calories','')) if isinstance(nutrition,dict) else '','notes':'Imported from structured recipe data. Verify quantities and instructions before cooking.'}})
  except Exception as e:return self.respond(422,{'error':'Could not import this page: '+str(e)[:160]})
if __name__=='__main__':
 print('Prep & Plate running at http://localhost:8000');ThreadingHTTPServer((os.environ.get('HOST','127.0.0.1'),int(os.environ.get('PORT','8000'))),Handler).serve_forever()
