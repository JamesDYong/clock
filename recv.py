from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse

HTML = '''<meta name=viewport content="width=device-width,initial-scale=1"><meta charset=utf-8>
<form method=POST style="padding:20px;font-family:sans-serif">
<h3>iPad 백업 데이터 PC 저장</h3>
<textarea name=d style="width:100%;height:200px" placeholder="여기에 JSON 백업 코드를 붙여넣으세요"></textarea><br><br>
<button style="font-size:20px;padding:15px 30px;background:#ff9f0a;border:none;border-radius:8px;font-weight:bold">PC로 저장하기</button>
</form>'''

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.send_header('Content-type','text/html; charset=utf-8'); self.end_headers()
        self.wfile.write(HTML.encode())
    def do_POST(self):
        l = int(self.headers['Content-Length'])
        data = urllib.parse.parse_qs(self.rfile.read(l).decode())['d'][0]
        open('ipad_backup.json', 'w', encoding='utf-8').write(data)
        self.send_response(200); self.send_header('Content-type','text/html; charset=utf-8'); self.end_headers()
        self.wfile.write('<h2>저장 완료! PC 폴더의 ipad_backup.json 파일을 확인하세요.</h2>'.encode())

print("수신 대기 중...")
HTTPServer(('0.0.0.0', 8000), H).serve_forever()
