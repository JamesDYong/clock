s = open("clock.html", "r", encoding="utf-8").read()
old = s[s.find("function tg()"):s.find("function u()")]
new = '''function rsZ(file,cb){
  var u0=URL.createObjectURL(file),img=new Image();
  img.onload=function(){
    var w=img.width,h=img.height,mx=1024;
    if(w>mx||h>mx){if(w>h){h=Math.round(h*mx/w);w=mx}else{w=Math.round(w*mx/h);h=mx}}
    var cv=document.createElement("canvas");cv.width=w;cv.height=h;
    cv.getContext("2d").drawImage(img,0,0,w,h);
    URL.revokeObjectURL(u0);
    cb(cv.toDataURL("image/jpeg",0.8));
  };
  img.onerror=function(){URL.revokeObjectURL(u0);cb("")};
  img.src=u0;
}
function tg(){if(ps.length==0){fi.value="";fi.click();return}md=1-md;pf.style.display=md?"flex":"none"}
function ld(f){
  if(!f||!f.length)return;
  if(pt)clearInterval(pt);
  ps=[];ix=0;md=1;pf.style.display="flex";
  var arr=Array.prototype.slice.call(f),idx=0;
  function nxt(){
    if(idx>=arr.length){if(ps.length>1)stP();return}
    rsZ(arr[idx++],function(d){
      if(d){ps.push(d);if(ps.length==1){im.style.opacity=1;im.src=d}}
      nxt();
    });
  }
  nxt();
}
'''
open("clock.html", "w", encoding="utf-8").write(s.replace(old, new))
print("PATCH OK!")
