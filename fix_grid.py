s = open("index.html", "r", encoding="utf-8").read()

old_css = s[s.find(".mgrid{"):s.find(".hrt{")]
new_css = ".mgrid{display:-webkit-flex;display:flex;-webkit-flex-wrap:wrap;flex-wrap:wrap;width:100%;text-align:center}.mcell,.mhead{width:13.2%;margin:0.54%;box-sizing:border-box;border-radius:1.2vw;display:-webkit-flex;display:flex;-webkit-flex-direction:column;flex-direction:column;-webkit-justify-content:center;justify-content:center;-webkit-align-items:center;align-items:center}.mhead{height:3.6vw;font-size:2.2vw;font-weight:700}.mcell{height:5.8vw;font-size:2.8vw;background:#222226;position:relative}.mcell.sun,.mcell.hol{color:#ff453a;font-weight:700}.mcell.tod{border:1.5px solid #ff9f0a}"
s = s.replace(old_css, new_css)

s = s.replace('var hd=document.createElement("div");hd.style.fontSize="2.2vw";', 'var hd=document.createElement("div");hd.className="mhead";')
s = s.replace('mgrid.appendChild(document.createElement("div"))', 'var eb=document.createElement("div");eb.className="mcell";eb.style.background="transparent";mgrid.appendChild(eb)')

open("index.html", "w", encoding="utf-8").write(s)
print("7-COL CALENDAR GRID READY!")
