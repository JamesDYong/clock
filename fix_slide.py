s = open("clock.html", "r", encoding="utf-8").read()
old = s[s.find("function stP()"):s.find("function u()")]
new = '''function stP(){
  if(pt)clearInterval(pt);
  pt=setInterval(function(){
    if(md&&ps.length>1){
      im.style.opacity=0;
      setTimeout(function(){ix=(ix+1)%ps.length;im.src=ps[ix];im.style.opacity=1},800);
    }
  },10000);
}
function tg(){if(ps.length==0){fi.value="";fi.click();return}md=1-md;pf.style.display=md?"flex":"none"}
function ld(f){
  if(!f||!f.length)return;
  if(pt)clearInterval(pt);
  ps=[];ix=0;md=1;pf.style.display="flex";
  var arr=Array.prototype.slice.call(f),idx=0;
  function nxt(){
    if(idx>=arr.length){if(ps.length>1)stP();return}
    var r=new FileReader();
    r.onload=function(e){
      ps.push(e.target.result);
      if(ps.length==1){im.style.opacity=1;im.src=ps[0]}
      nxt();
    };
    r.onerror=function(){nxt()};
    r.readAsDataURL(arr[idx++]);
  }
  nxt();
}
'''
open("clock.html", "w", encoding="utf-8").write(s.replace(old, new))
print("SLIDE FIX OK!")
