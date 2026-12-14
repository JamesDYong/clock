s = open("index.html", "r", encoding="utf-8").read()

bad_srch = s[s.find("function srchW()"):s.find("function wDesc(")]
good_srch = '''function srchW(){
  var q=wkw.value.replace(/^\\s+|\\s+$/g,"");if(!q)return;
  wres.innerHTML="<div style='font-size:2.5vw;color:#aaa'>검색 중...</div>";
  var x=new XMLHttpRequest();
  var h=String.fromCharCode(104,116,116,112,115,58,47,47,103,101,111,99,111,100,105,110,103,45,97,112,105,46,111,112,101,110,45,109,101,116,101,111,46,99,111,109,47,118,49,47,115,101,97,114,99,104,63,110,97,109,101,61);
  x.open("GET",h+encodeURIComponent(q)+"&count=5&language=ko&format=json",true);
  x.onload=function(){
    wres.innerHTML="";
    if(x.status==200){
      try{
        var j=JSON.parse(x.responseText);
        if(!j.results||!j.results.length){wres.innerHTML="<div style='font-size:2.5vw;color:#ff453a'>검색 결과가 없습니다.</div>";return}
        for(var i=0;i<j.results.length;i++){
          var r=j.results[i],lb=r.name+(r.admin1?" ("+r.admin1+")":"");
          var div=document.createElement("div");div.className="evitem";
          div.innerHTML="<span>"+lb+"</span><span style='color:#ff9f0a;font-weight:700'>+ 추가</span>";
          (function(nm,la,lo){div.onclick=function(){
            for(var k=0;k<wLocs.length;k++){if(wLocs[k].name==nm)return}
            wLocs.push({name:nm,lat:la,lon:lo});svWL();rnWL();fwAll();wres.innerHTML="";
          }})(r.name,r.latitude,r.longitude);
          wres.appendChild(div);
        }
      }catch(e){}
    }
  };
  x.send();
}
'''

bad_fw = s[s.find("function fwOne("):s.find("function fwAll()")]
good_fw = '''function fwOne(loc){
  var x=new XMLHttpRequest();
  var b=String.fromCharCode(104,116,116,112,115,58,47,47,97,112,105,46,111,112,101,110,45,109,101,116,101,111,46,99,111,109,47,118,49,47,102,111,114,101,99,97,115,116,63,108,97,116,105,116,117,100,101,61);
  var u=b+loc.lat+"&longitude="+loc.lon+"&current=temperature_2m,weather_code&daily=precipitation_probability_max&timezone=auto&forecast_days=1";
  x.open("GET",u,true);
  x.onload=function(){
    if(x.status==200){
      try{
        var j=JSON.parse(x.responseText),tp=Math.round(j.current.temperature_2m),wc=j.current.weather_code;
        var pp=(j.daily&&j.daily.precipitation_probability_max)?j.daily.precipitation_probability_max[0]:0;
        wData[loc.name]={tp:tp,wc:wc,ds:wDesc(wc),pp:pp};
      }catch(e){}
    }
  };
  x.send();
}
'''

s = s.replace(bad_srch, good_srch).replace(bad_fw, good_fw)
open("index.html", "w", encoding="utf-8").write(s)
print("SYNTAX & WEATHER URL FIXED!")
