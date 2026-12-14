s = open("index.html", "r", encoding="utf-8").read()
old = s[s.find("var wErr="):s.find("function mkWeatherMsg()")]
new = '''var wErr="";
function fwAll(){
  var x=new XMLHttpRequest();
  x.open("GET","weather.json?t="+new Date().getTime(),true);
  x.timeout=5000;
  x.onload=function(){
    if(x.status==200){
      try{
        var j=JSON.parse(x.responseText);
        if(j&&j.cities){wData=j.cities;wErr="";if(mdw2.style.display=="flex")rnWL();return}
      }catch(e){wErr="데이터오류"}
    }else{wErr="HTTP "+x.status}
    if(mdw2.style.display=="flex")rnWL();
  };
  x.onerror=function(){wErr="연결오류";if(mdw2.style.display=="flex")rnWL()};
  x.ontimeout=function(){wErr="시간초과";if(mdw2.style.display=="flex")rnWL()};
  x.send();
}
setTimeout(fwAll,500);setInterval(fwAll,900000);
'''
open("index.html", "w", encoding="utf-8").write(s.replace(old, new))
print("SAME-ORIGIN WEATHER READY!")
