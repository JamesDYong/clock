import base64
b = base64.b64encode(open("clock.html", "rb").read()).decode()
html = f'''<!DOCTYPE html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>
<body style="background:#000;color:#fff;display:flex;flex-direction:column;justify-content:center;align-items:center;height:90vh;font-family:sans-serif">
<a href="data:text/html;base64,{b}" target="_blank" style="font-size:28px;padding:25px 50px;background:#ff9f0a;color:#000;text-decoration:none;border-radius:15px;font-weight:bold">OPEN CLOCK</a>
<p style="margin-top:30px;color:#aaa;font-size:18px">터치하면 새 탭으로 시계가 열립니다</p>
</body></html>'''
open("link.html", "w", encoding="utf-8").write(html)
print("LINK READY!")
