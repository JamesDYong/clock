s = open("index.html", "r", encoding="utf-8").read()

s = s.replace(".mcell{height:5.8vw;", ".mcell{height:6.6vw;")
s = s.replace(".hrt{font-size:1.8vw;line-height:1;margin-top:0.2vw;color:#0a84ff}", ".hrt{font-size:1.7vw;line-height:1;margin-top:0.2vw;color:#0a84ff}.hnm{font-size:1.4vw;line-height:1;margin-top:0.2vw;color:#ff453a;white-space:nowrap;overflow:hidden;max-width:95%}")
s = s.replace(".sub{margin:0;display:flex;gap:2.5vw;align-items:center;", ".sub{width:92.5vw;margin:0;display:flex;gap:2.5vw;align-items:center;justify-content:center;")
s = s.replace('<span class="dd" id="dd"></span>', '<span class="dd" id="dd" style="flex-shrink:0"></span>')

old_hol = s[s.find("function isHol("):s.find("function hasEv(")]
new_hol = '''function getHol(y,m,d){
  var k=(m<10?"0":"")+m+"-"+(d<10?"0":"")+d;
  var fx={"01-01":"신정","03-01":"삼일절","05-05":"어린이날","06-06":"현충일","08-15":"광복절","10-03":"개천절","10-09":"한글날","12-25":"성탄절"};
  if(fx[k])return fx[k];
  var sp={"2026-02-16":"설연휴","2026-02-17":"설날","2026-02-18":"설연휴","2026-05-24":"부처님오신날","2026-09-24":"추석연휴","2026-09-25":"추석","2026-09-26":"추석연휴","2027-02-06":"설연휴","2027-02-07":"설날","2027-02-08":"설연휴","2027-05-13":"부처님오신날","2027-09-14":"추석연휴","2027-09-15":"추석","2027-09-16":"추석연휴","2028-01-26":"설연휴","2028-01-27":"설날","2028-01-28":"설연휴","2028-05-02":"부처님오신날","2028-10-02":"추석연휴","2028-10-03":"추석","2028-10-04":"추석연휴"};
  return sp[y+"-"+k]||"";
}
'''
s = s.replace(old_hol, new_hol)

old_addev = s[s.find("function addEv()"):s.find("function dlEv(")]
new_addev = '''function addEv(){
  if(!itx.value)return;
  var ny=Number(dy.value),nm=Number(dm.value),nd=Number(dd2.value),nr=Number(drp.value);
  for(var i=evs.length-1;i>=0;i--){
    if(evs[i].m==nm&&evs[i].d==nd&&(evs[i].r==1||evs[i].y==ny))evs.splice(i,1);
  }
  evs.push({y:ny,m:nm,d:nd,t:itx.value,r:nr});
  svEv();rnEv();itx.value="";if(vm)rnCal();u();
}
'''
s = s.replace(old_addev, new_addev)

old_rncal_loop = s[s.find("for(var d=1;d<=last;d++){"):s.find("function getNxt()")]
new_rncal_loop = '''for(var d=1;d<=last;d++){
    var c=document.createElement("div");c.className="mcell";
    var dow=(f1+d-1)%7,hn=getHol(vy,vmo+1,d);
    if(dow==0||hn)c.className+=" sun";
    if(vy==now.getFullYear()&&vmo==now.getMonth()&&d==now.getDate())c.className+=" tod";
    var subH="";
    if(hn)subH+="<span class='hnm'>"+hn+"</span>";
    if(hasEv(vy,vmo+1,d))subH+="<span class='hrt'>&#9829;</span>";
    c.innerHTML="<span>"+d+"</span>"+subH;
    (function(day){c.onclick=function(){opD(vy,vmo+1,day)}})(d);
    mgrid.appendChild(c);
  }
}
'''
s = s.replace(old_rncal_loop, new_rncal_loop)

open("index.html", "w", encoding="utf-8").write(s)
print("DETAIL POLISH READY!")
