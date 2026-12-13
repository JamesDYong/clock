s = open("index.html", "r", encoding="utf-8").read()
old = s[s.find("function dbO("):s.find("function u()")]
new = '''function svP(){
  try{
    localStorage.setItem("pc", String(ps.length));
    for(var i=0;i<ps.length;i++) localStorage.setItem("p"+i, ps[i]);
  }catch(e){}
}
try{
  var pc = Number(localStorage.getItem("pc")||0);
  if(pc>0){
    for(var k=0;k<pc;k++){var d=localStorage.getItem("p"+k);if(d)ps.push(d)}
    if(ps.length){im.src=ps[0];if(ps.length>1)stP()}
  }
}catch(e){}
function opM(){sh.value=ah;sm.value=am;mdw.style.display="flex"}
function svM(){ah=Number(sh.value);am=Number(sm.value);var s=(ah<10?"0":"")+ah+":"+(am<10?"0":"")+am;tb.innerText=s;mdw.style.display="none";try{localStorage.setItem("at",s)}catch(e){}}
function opD(){dy.value=ty;dm.value=tmo;dd2.value=tda;itx.value=mm.innerText;mdd.style.display="flex"}
function svD(){ty=Number(dy.value);tmo=Number(dm.value);tda=Number(dd2.value);mm.innerText=itx.value;mdd.style.display="none";try{localStorage.setItem("dt",ty+"-"+tmo+"-"+tda);localStorage.setItem("mt",itx.value)}catch(e){}u()}
function fw(){
  var x=new XMLHttpRequest();
  x.open(String.fromCharCode(71,69,84),String.fromCharCode(104,116,116,112,115,58,47,47,119,116,116,114,46,105,110,47,71,111,121,97,110,103,63,102,111,114,109,97,116,61,106,49),true);
  x.onload=function(){if(x.status==200){try{var j=JSON.parse(x.responseText),c=j.current_condition[0];wt=String.fromCharCode(32,50724,45720,32,44256,50577,49884,32,44592,50728,51008,32)+c.temp_C+String.fromCharCode(46020,44,32,49845,46020,45716,32)+c.humidity+String.fromCharCode(54532,47196,51077,45768,45796,46)}catch(e){}}};
  x.send();
}
fw();setInterval(fw,3600000);
function pNote(f){if(!ac)ac=new(window.AudioContext||window.webkitAudioContext)();if(ac.state=="suspended")ac.resume();var o=ac.createOscillator(),g=ac.createGain();o.type="sine";o.frequency.value=f;g.gain.setValueAtTime(0.001,ac.currentTime);g.gain.exponentialRampToValueAtTime(0.25,ac.currentTime+0.05);g.gain.exponentialRampToValueAtTime(0.0001,ac.currentTime+1.4);o.connect(g);g.connect(ac.destination);o.start();o.stop(ac.currentTime+1.45)}
function stM(){if(pl)return;pl=1;ni=0;vb.innerText="STOP";vb.style.color="#ff9f0a";pNote(nt[0]);tm=setInterval(function(){ni=(ni+1)%nt.length;pNote(nt[ni])},650)}
function spM(){pl=0;if(tm)clearInterval(tm);vb.innerText="BRIEFING";vb.style.color="#96969b"}
function btn(){if(pl){spM();return}if(!ac)ac=new(window.AudioContext||window.webkitAudioContext)();if(ac.state=="suspended")ac.resume();spk()}
function spk(){
  if(!window.speechSynthesis){stM();return}
  var d=new Date();
  var m1=String.fromCharCode(51339,51008,32,50500,52840,51077,45768,45796,46,32,54788,51116,32)+d.getHours()+String.fromCharCode(49884,32)+d.getMinutes()+String.fromCharCode(48516,51077,45768,45796,46)+wt+String.fromCharCode(32,50724,45720,46020,32,54665,48373,54620,32,54616,47336,32,48372,45236,49464,50836,46);
  var u=new SpeechSynthesisUtterance(m1);
  u.lang="ko-KR";
  u.rate=0.95;
  u.onend=function(){stM()};
  u.onerror=function(){stM()};
  window.speechSynthesis.cancel();
  window.speechSynthesis.speak(u);
}
function stP(){
  if(pt)clearInterval(pt);
  pt=setInterval(function(){
    if(md&&ps.length>1){
      im.style.opacity=0;
      setTimeout(function(){
        ix=(ix+1)%ps.length;
        im.onload=function(){im.style.opacity=1};
        im.src=ps[ix];
      },950);
    }
  },10000);
}
function tg(){if(ps.length==0){fi.value="";fi.click();return}md=1-md;pf.style.display=md?"flex":"none"}
function rsZ(file,cb){
  var r=new FileReader();
  r.onload=function(e){
    var img=new Image();
    img.onload=function(){
      var w=img.width,h=img.height,mx=800;
      if(w>mx||h>mx){if(w>h){h=Math.round(h*mx/w);w=mx}else{w=Math.round(w*mx/h);h=mx}}
      var cv=document.createElement("canvas");cv.width=w;cv.height=h;
      cv.getContext("2d").drawImage(img,0,0,w,h);
      cb(cv.toDataURL("image/jpeg",0.65));
    };
    img.onerror=function(){cb("")};
    img.src=e.target.result;
  };
  r.onerror=function(){cb("")};
  r.readAsDataURL(file);
}
function ld(f){
  if(!f||!f.length)return;
  if(pt)clearInterval(pt);
  try{var oldC=Number(localStorage.getItem("pc")||0);for(var j=0;j<oldC;j++)localStorage.removeItem("p"+j)}catch(e){}
  ps=[];ix=0;md=1;pf.style.display="flex";
  var arr=Array.prototype.slice.call(f),idx=0;
  function nxt(){
    if(idx>=arr.length){if(ps.length>1)stP();svP();return}
    rsZ(arr[idx++],function(d){
      if(d){ps.push(d);if(ps.length==1){im.style.opacity=1;im.src=d}}
      nxt();
    });
  }
  nxt();
}
'''
open("index.html", "w", encoding="utf-8").write(s.replace(old, new))
print("SAVE FIX OK!")
