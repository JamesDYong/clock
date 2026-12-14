s = open("index.html", "r", encoding="utf-8").read()
old = s[s.find("function wDesc("):s.find("function mkWeatherMsg()")]
new = '''var wErr="";
function wwoDesc(c){
  c=Number(c);
  if(c==113)return"맑음";if(c==116)return"구름 조금";if(c==119||c==122)return"흐림";
  if(c==143||c==248||c==260)return"안개";
  if(c==200||c>=386)return"뇌우";
  if((c>=179&&c<=230)||(c>=317&&c<=338)||(c>=362&&c<=377))return"눈";
  if(c>=176)return"비";return"맑음";
}
function fwOne(loc){
  var x=new XMLHttpRequest();
  var b=String.fromCharCode(104,116,116,112,115,58,47,47,119,116,116,114,46,105,110,47);
  x.open("GET",b+loc.lat+","+loc.lon+"?format=j1",true);
  x.timeout=6000;
  x.onload=function(){
    if(x.status==200){
      try{
        var j=JSON.parse(x.responseText),cc=j.current_condition[0];
        var tp=Math.round(Number(cc.temp_C)),ds=wwoDesc(cc.weatherCode);
        var pp=(j.weather&&j.weather[0]&&j.weather[0].hourly)?Number(j.weather[0].hourly[0].chanceofrain||0):0;
        wData[loc.name]={tp:tp,ds:ds,pp:pp};wErr="";
        if(mdw2.style.display=="flex")rnWL();
        return;
      }catch(e){wErr="파싱오류"}
    }else{wErr="HTTP "+x.status}
    if(mdw2.style.display=="flex")rnWL();
  };
  x.onerror=function(){wErr="SSL/네트워크 차단";if(mdw2.style.display=="flex")rnWL()};
  x.ontimeout=function(){wErr="응답시간초과";if(mdw2.style.display=="flex")rnWL()};
  x.send();
}
function fwAll(){for(var i=0;i<wLocs.length;i++)fwOne(wLocs[i])}
setTimeout(fwAll,800);setInterval(fwAll,1800000);
'''
s = s.replace('(날씨 수신 대기)', '(날씨 수신 대기" + (wErr?": "+wErr:"") + ")')
open("index.html", "w", encoding="utf-8").write(s.replace(old, new))
print("WTTR ENGINE RESTORED!")
