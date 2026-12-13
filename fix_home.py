s = open("clock.html", "r", encoding="utf-8").read()
old = s[s.find("function rsZ("):s.find("function u()")]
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
  for(var j=0;j<ps.length;j++){try{URL.revokeObjectURL(ps[j])}catch(e){}}
  ps=[];
  for(var i=0;i<f.length;i++)ps.push(URL.createObjectURL(f[i]));
  ix=0;im.style.opacity=1;im.src=ps[0];md=1;pf.style.display="flex";
  stP();
}
'''
s = s.replace(old, new).replace(".pf img{", ".pf img{-webkit-transform:translateZ(0);transform:translateZ(0);")
open("clock.html", "w", encoding="utf-8").write(s)
print("HOME FIX OK!")
