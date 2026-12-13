s = open("clock.html", "r", encoding="utf-8").read()
old = s[s.find("function stP()"):s.find("function tg()")]
new = '''function stP(){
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
'''
open("clock.html", "w", encoding="utf-8").write(s.replace(old, new))
print("FADE FIX OK!")
