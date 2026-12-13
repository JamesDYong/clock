import base64
b = base64.b64encode(open("clock.html", "rb").read()).decode()
html = f'''<!DOCTYPE html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>
<body style="background:#000;color:#fff;text-align:center;padding:30px">
<button id="btn" onclick="t.focus();t.select();document.execCommand('copy');btn.innerText='COPIED!'" style="font-size:28px;padding:20px 40px;background:#ff9f0a;border:none;border-radius:12px;font-weight:bold">COPY CLOCK URL</button>
<br><br>
<textarea id="t" style="width:90%;height:250px;font-size:14px">data:text/html;base64,{b}</textarea>
</body></html>'''
open("copy.html", "w", encoding="utf-8").write(html)
print("DONE!")
