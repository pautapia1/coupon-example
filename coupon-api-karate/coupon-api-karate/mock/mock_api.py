# API simulada (datos ficticios). Uso: python3 mock/mock_api.py
import json
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
T={"CART-100":100,"CART-4999":49.99,"CART-50":50}
class H(BaseHTTPRequestHandler):
    def do_POST(self):
        b=json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        code=self.path.split('/')[2]; v=T[b['cartId']]
        if code=='EXPIRED2026': st,r=400,{"applied":False,"errorCode":"COUPON_EXPIRED"}
        elif v<50: st,r=400,{"applied":False,"errorCode":"COUPON_MIN_NOT_MET"}
        else: st,r=200,{"applied":True,"discount":v/10,"finalAmount":v-v/10}
        d=json.dumps(r).encode(); self.send_response(st); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(d))); self.end_headers(); self.wfile.write(d)
print('Mock en http://localhost:8080')
ThreadingHTTPServer(('127.0.0.1',8080),H).serve_forever()
