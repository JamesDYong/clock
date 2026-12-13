s = open("index.html", "r", encoding="utf-8").read()

css_add = """.b.cal .c{width:30vw;height:36vw;font-size:15.5vw}.b.cal .h,.b.cal .f{width:30vw;height:18vw}.b.cal .t i,.b.cal .ft i,.b.cal .bt i,.b.cal .fb i{height:36vw;line-height:36vw}.b.cal .bt i,.b.cal .fb i{-webkit-transform:translateY(-18vw);transform:translateY(-18vw)}.b.cal .ap{font-size:2.8vw;top:2vw;left:2.4vw}</style>"""
s = s.replace("</style>", css_add)

html_card = """<div class="c" id="mc"><div class="h t"><i id="mt"></i></div><div class="h bt"><i id="mb"></i></div><div class="f ft"><i id="mft"></i></div><div class="f fb"><i id="mfb"></i></div></div>
  <div class="c" id="dc" style="display:none"><div class="h t"><i id="dt2"></i></div><div class="h bt"><i id="db"></i></div><div class="f ft"><i id="dft"></i></div><div class="f fb"><i id="dfb"></i></div></div>"""
s = s.replace('<div class="c" id="mc"><div class="h t"><i id="mt"></i></div><div class="h bt"><i id="mb"></i></div><div class="f ft"><i id="mft"></i></div><div class="f fb"><i id="mfb"></i></div></div>', html_card)

btn_add = """<div class="vr">
  <div class="vb" id="cb" onclick="tgC()">CALENDAR</div>"""
s = s.replace('<div class="vr">', btn_add)

js_add = """var cm=0,ds=["SUN","MON","TUE","WED","THU","FRI","SAT"],ms2=["JAN","FEB","MAR","APR","MAY","JUN","JUL","AUG","SEP","OCT","NOV","DEC"];
function tgC(){
  cm=1-cm;
  var bx=document.querySelector(".b");
  if(cm){bx.className="b cal";dc.style.display="block";cb.innerText="CLOCK"}
  else{bx.className="b";dc.style.display="none";cb.innerText="CALENDAR"}
  u();
}
function u(){
  var d=new Date(),h=d.getHours(),m=d.getMinutes();
  if(h==ah&&m==am&&!sp){sp=1;spk()}if(m!=am)sp=0;
  var apv=h>=12?"PM":"AM";
  if(h>12)h-=12;if(h==0)h=12;
  var hs=(h<10?"0":"")+h,ms=(m<10?"0":"")+m;
  sc.innerText=apv+" "+hs+":"+ms;
  if(cm){
    ap.innerText=d.getFullYear();
    var w1=ds[d.getDay()],w2=ms2[d.getMonth()],w3=(d.getDate()<10?"0":"")+d.getDate();
    ht.innerText=hb.innerText=w1;mt.innerText=mb.innerText=w2;dt2.innerText=db.innerText=w3;
    dt.innerText=apv+" "+hs+":"+ms;
    lh=0;lm=0;
  }else{
    ap.innerText=apv;
    if(!lh){lh=hs;ht.innerText=hb.innerText=hs}else if(lh!=hs){ht.innerText=hs;hb.innerText=lh;hft.innerText=lh;hfb.innerText=hs;hc.className="c";void hc.offsetWidth;hc.className="c on";setTimeout(function(){hb.innerText=hs;hc.className="c"},2440);lh=hs}
    if(!lm){lm=ms;mt.innerText=mb.innerText=ms}else if(lm!=ms){mt.innerText=ms;mb.innerText=lm;mft.innerText=lm;mfb.innerText=ms;mc.className="c";void mc.offsetWidth;mc.className="c on";setTimeout(function(){mb.innerText=ms;mc.className="c"},2440);lm=ms}
    dt.innerText=d.toDateString();
  }
  var t=new Date(ty,tmo-1,tda),n=new Date(d.getFullYear(),d.getMonth(),d.getDate()),df=Math.round((t-n)/86400000);
  dd.innerText=df>0?"D-"+df:(df==0?"D-DAY":"D+"+Math.abs(df));
}"""

old_u = s[s.find("function u()"):s.find("setInterval(u,1000);")]
s = s.replace(old_u, js_add + "\n")
open("index.html", "w", encoding="utf-8").write(s)
print("CALENDAR MODE READY!")
