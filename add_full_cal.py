s = open("index.html", "r", encoding="utf-8").read()

css_add = """.mc2{display:none;width:92.5vw;background:#18181a;border-radius:3vw;padding:2vw 2.5vw;box-sizing:border-box}.mh{display:flex;justify-content:space-between;align-items:center;margin-bottom:1.5vw;font-size:3.5vw;font-weight:700}.mgrid{display:grid;grid-template-columns:repeat(7,1fr);gap:0.8vw;text-align:center}.mcell{height:6.2vw;display:flex;flex-direction:column;justify-content:center;align-items:center;border-radius:1.2vw;font-size:2.8vw;background:#222226;position:relative}.mcell.sun,.mcell.hol{color:#ff453a;font-weight:700}.mcell.tod{border:1.5px solid #ff9f0a}.hrt{font-size:1.8vw;line-height:1;margin-top:0.2vw;color:#0a84ff}.evlist{width:75vw;max-height:28vh;overflow-y:auto;display:flex;flex-direction:column;gap:1.2vw}.evitem{display:flex;justify-content:space-between;align-items:center;background:#2c2c30;padding:1.2vw 2vw;border-radius:1.2vw;font-size:2.8vw}.delb{color:#ff453a;font-weight:700;padding:0.5vw 1.5vw}</style>"""
s = s.replace("</style>", css_add)

cal_box = """<div class="mc2" id="mc2">
  <div class="mh"><span onclick="mvM(-1)" style="padding:0 2vw">&lt;</span><span id="mtitle"></span><span onclick="mvM(1)" style="padding:0 2vw">&gt;</span></div>
  <div class="mgrid" id="mgrid"></div>
</div>
<div class="dt" id="dt"></div>"""
s = s.replace('<div class="dt" id="dt"></div>', cal_box)

btn_m = """<div class="vb" id="cb" onclick="tgC()">CALENDAR</div><div class="vb" id="mb3" onclick="tgM()" style="display:none">MONTH</div>"""
s = s.replace('<div class="vb" id="cb" onclick="tgC()">CALENDAR</div>', btn_m)

modal_ev = """<div class="md" id="mdd">
  <div class="mbx">
    <div class="evlist" id="evl"></div>
    <div class="sel"><select id="dy"></select><select id="dm"></select><select id="dd2"></select><select id="drp"><option value="1">매년</option><option value="0">1회</option></select></div>
    <div class="sel"><input type="text" id="itx" placeholder="기념일 문구" style="width:48vw"><div class="ok" onclick="addEv()" style="padding:1.5vw 3vw">추가</div></div>
    <div class="ok" onclick="mdd.style.display='none'" style="background:#444;color:#fff">닫기</div>
  </div>
</div>"""
old_mdd = s[s.find('<div class="md" id="mdd">'):s.find('<input type="file"')]
s = s.replace(old_mdd, modal_ev + "\n")

js_new = """var evs=[],vm=0,vy=new Date().getFullYear(),vmo=new Date().getMonth();
try{var sev=localStorage.getItem("evs");if(sev)evs=JSON.parse(sev)}catch(e){}
if(!evs.length){evs=[{y:ty,m:tmo,d:tda,t:mm.innerText,r:0}]}
function svEv(){try{localStorage.setItem("evs",JSON.stringify(evs))}catch(e){}}
function isHol(y,m,d){
  var k=(m<10?"0":"")+m+"-"+(d<10?"0":"")+d;
  var fx=["01-01","03-01","05-05","06-06","08-15","10-03","10-09","12-25"];
  if(fx.indexOf(k)!=-1)return 1;
  var sp=["2026-02-16","2026-02-17","2026-02-18","2026-05-24","2026-09-24","2026-09-25","2026-09-26","2027-02-06","2027-02-07","2027-02-08","2027-05-13","2027-09-14","2027-09-15","2027-09-16","2028-01-26","2028-01-27","2028-01-28","2028-05-02","2028-10-02","2028-10-03","2028-10-04"];
  return sp.indexOf(y+"-"+k)!=-1?1:0;
}
function hasEv(y,m,d){
  for(var i=0;i<evs.length;i++){
    if(evs[i].m==m&&evs[i].d==d&&(evs[i].r==1||evs[i].y==y))return 1;
  }
  return 0;
}
function opD(py,pm,pd){
  var now=new Date();
  dy.value=py||now.getFullYear();dm.value=pm||(now.getMonth()+1);dd2.value=pd||now.getDate();itx.value="";
  rnEv();mdd.style.display="flex";
}
function rnEv(){
  evl.innerHTML="";
  for(var i=0;i<evs.length;i++){
    var e=evs[i],div=document.createElement("div");div.className="evitem";
    div.innerHTML="<span>"+(e.r?"[매년] ":e.y+".")+e.m+"."+e.d+" - "+e.t+"</span><span class='delb' onclick='dlEv("+i+")'>삭제</span>";
    evl.appendChild(div);
  }
}
function addEv(){
  if(!itx.value)return;
  evs.push({y:Number(dy.value),m:Number(dm.value),d:Number(dd2.value),t:itx.value,r:Number(drp.value)});
  svEv();rnEv();itx.value="";if(vm)rnCal();u();
}
function dlEv(i){evs.splice(i,1);svEv();rnEv();if(vm)rnCal();u()}
function tgC(){
  cm=1-cm;vm=0;mc2.style.display="none";mb3.innerText="MONTH";
  var bx=document.querySelector(".b");
  if(cm){bx.style.display="flex";bx.className="b cal";dc.style.display="block";cb.innerText="CLOCK";mb3.style.display="block"}
  else{bx.style.display="flex";bx.className="b";dc.style.display="none";cb.innerText="CALENDAR";mb3.style.display="none"}
  u();
}
function tgM(){
  vm=1-vm;var bx=document.querySelector(".b");
  if(vm){var d=new Date();vy=d.getFullYear();vmo=d.getMonth();bx.style.display="none";mc2.style.display="block";mb3.innerText="DAY";rnCal()}
  else{bx.style.display="flex";mc2.style.display="none";mb3.innerText="MONTH"}
}
function mvM(dir){vmo+=dir;if(vmo<0){vmo=11;vy--}if(vmo>11){vmo=0;vy++}rnCal()}
function rnCal(){
  mtitle.innerText=vy+". "+(vmo+1);
  mgrid.innerHTML="";
  var wds=["SUN","MON","TUE","WED","THU","FRI","SAT"];
  for(var w=0;w<7;w++){var hd=document.createElement("div");hd.style.fontSize="2.2vw";hd.style.color=w==0?"#ff453a":"#888";hd.innerText=wds[w];mgrid.appendChild(hd)}
  var f1=new Date(vy,vmo,1).getDay(),last=new Date(vy,vmo+1,0).getDate(),now=new Date();
  for(var b=0;b<f1;b++){mgrid.appendChild(document.createElement("div"))}
  for(var d=1;d<=last;d++){
    var c=document.createElement("div");c.className="mcell";
    var dow=(f1+d-1)%7;
    if(dow==0||isHol(vy,vmo+1,d))c.className+=" sun";
    if(vy==now.getFullYear()&&vmo==now.getMonth()&&d==now.getDate())c.className+=" tod";
    var hrt=hasEv(vy,vmo+1,d)?"<span class='hrt'>&#9829;</span>":"";
    c.innerHTML="<span>"+d+"</span>"+hrt;
    (function(day){c.onclick=function(){opD(vy,vmo+1,day)}})(d);
    mgrid.appendChild(c);
  }
}
function getNxt(){
  if(!evs.length)return null;
  var now=new Date(),td=new Date(now.getFullYear(),now.getMonth(),now.getDate()),best=null,minD=999999;
  for(var i=0;i<evs.length;i++){
    var e=evs[i],t=new Date(e.r?now.getFullYear():e.y,e.m-1,e.d);
    if(e.r&&t<td)t=new Date(now.getFullYear()+1,e.m-1,e.d);
    var df=Math.round((t-td)/86400000);
    if(df>=0&&df<minD){minD=df;best={df:df,t:e.t}}
  }
  if(!best){
    var e0=evs[0],t0=new Date(e0.y,e0.m-1,e0.d);
    best={df:Math.round((t0-td)/86400000),t:e0.t};
  }
  return best;
}"""

s = s.replace("function opD(){dy.value=ty;dm.value=tmo;dd2.value=tda;itx.value=mm.innerText;mdd.style.display=\"flex\"}", "")
s = s.replace("function svD(){ty=Number(dy.value);tmo=Number(dm.value);tda=Number(dd2.value);mm.innerText=itx.value;mdd.style.display=\"none\";try{localStorage.setItem(\"dt\",ty+\"-\"+tmo+\"-\"+tda);localStorage.setItem(\"mt\",itx.value)}catch(e){}u()}", "")
old_tgc = s[s.find("function tgC()"):s.find("function u()")]
s = s.replace(old_tgc, js_new + "\n")

old_dd_calc = s[s.find("var t=new Date(ty"):s.find("setInterval(u,1000);")]
new_dd_calc = """var nx=getNxt();
  if(nx){dd.innerText=nx.df>0?"D-"+nx.df:(nx.df==0?"D-DAY":"D+"+Math.abs(nx.df));mm.innerText=nx.t}
  else{dd.innerText="D-DAY";mm.innerText="일정을 등록하세요"}
}"""
s = s.replace(old_dd_calc, new_dd_calc + "\n")

open("index.html", "w", encoding="utf-8").write(s)
print("FULL CALENDAR & HEART READY!")
