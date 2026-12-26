"""Optional local preview and mock API. Does not store or forward inquiries.
Run: python3 local-server.py     then open http://127.0.0.1:8765/
Set inquiry-config.js to mode:'live', endpoint:'/api/inquiries' to exercise HTTP.
Use /api/inquiries?fail=1 to exercise the error response. Restore demo mode after testing.
"""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from collections import defaultdict
import json, re, time
ROOT=Path(__file__).resolve().parent
rates=defaultdict(list)
class Preview(SimpleHTTPRequestHandler):
 def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(ROOT),**kwargs)
 def log_message(self,*args):pass # Avoid logging form contents or request URLs.
 def reply(self,status,body):
  data=json.dumps(body).encode();self.send_response(status);self.send_header('Content-Type','application/json');self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
 def do_GET(self):
  if self.path.startswith('/__mobile'):
   data=b'<!doctype html><html><head><title>Madar 390px review</title></head><body style="margin:0;padding:12px;background:#e5f5f7"><iframe title="Madar mobile preview" src="/index.html?lang=ar" style="display:block;width:390px;height:780px;border:1px solid #00a9bd"></iframe></body></html>'
   self.send_response(200);self.send_header('Content-Type','text/html');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data);return
  super().do_GET()
 def do_POST(self):
  if self.path.split('?')[0]!='/api/inquiries':return self.reply(404,{'accepted':False})
  origin=self.headers.get('Origin');allowed={'http://127.0.0.1:8765','http://localhost:8765'}
  if origin and origin not in allowed:return self.reply(403,{'accepted':False})
  if self.headers.get('Content-Type','').split(';')[0]!='application/json':return self.reply(415,{'accepted':False})
  try:
   size=int(self.headers.get('Content-Length','0'))
   if size<1 or size>12000:return self.reply(413,{'accepted':False})
   data=json.loads(self.rfile.read(size))
   if not isinstance(data,dict):raise ValueError()
   values={k:str(data.get(k,'')) for k in ('name','email','interest','message','website')}
   if values['website'] or not 2<=len(values['name'].strip())<=120 or not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',values['email']) or not values['interest'] or not 10<=len(values['message'].strip())<=4000:raise ValueError()
  except (ValueError,TypeError,json.JSONDecodeError):return self.reply(422,{'accepted':False})
  now=time.monotonic();key=self.client_address[0];rates[key]=[t for t in rates[key] if now-t<60]
  if len(rates[key])>=10:return self.reply(429,{'accepted':False})
  rates[key].append(now)
  if 'fail=1' in self.path:return self.reply(503,{'accepted':False})
  self.reply(200,{'accepted':True,'demo':True})
if __name__=='__main__':
 print('Local preview: http://127.0.0.1:8765/ — mock submissions only')
 ThreadingHTTPServer(('127.0.0.1',8765),Preview).serve_forever()
