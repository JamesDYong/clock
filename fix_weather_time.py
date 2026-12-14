s = open("index.html", "r", encoding="utf-8").read()

# 초기 로딩 속도 개선 (UI 렌더링 후 0.8초 뒤 날씨 호출)
s = s.replace("fwAll();setInterval(fwAll,1800000);", "setTimeout(fwAll,800);setInterval(fwAll,1800000);")

old_blk = s[s.find("function rnWL()"):s.find("function stP()")]
new_blk = '''var kCities=[
  {n:"고양시 (경기도)",la:37.6584,lo:126.8320},{n:"일산동구 (고양시)",la:37.6586,lo:126.7749},{n:"일산서구 (고양시)",la:37.6752,lo:126.7506},{n:"덕양구 (고양시)",la:37.6375,lo:126.8322},
  {n:"성남시 (경기도)",la:37.4200,lo:127.1267},{n:"판교 (성남시 분당구)",la:37.3947,lo:127.1112},{n:"분당구 (성남시)",la:37.3827,lo:127.1189},
  {n:"서울특별시",la:37.5665,lo:126.9780},{n:"강남구 (서울)",la:37.5172,lo:127.0473},{n:"서초구 (서울)",la:37.4837,lo:127.0324},{n:"송파구 (서울)",la:37.5145,lo:127.1059},
  {n:"마포구 (서울)",la:37.5663,lo:126.9016},{n:"종로구 (서울)",la:37.5730,lo:126.9794},{n:"여의도 (서울 영등포구)",la:37.5219,lo:126.9245},
  {n:"수원시 (경기도)",la:37.2636,lo:127.0286},{n:"용인시 (경기도)",la:37.2411,lo:127.1776},{n:"수지구 (용인시)",la:37.3222,lo:127.0977},
  {n:"인천광역시",la:37.4563,lo:126.7052},{n:"송도 (인천 연수구)",la:37.3825,lo:126.6563},{n:"부천시 (경기도)",la:37.5034,lo:126.7660},
  {n:"안양시 (경기도)",la:37.3943,lo:126.9568},{n:"화성시 (경기도)",la:37.1995,lo:126.8312},{n:"동탄 (화성시)",la:37.2005,lo:127.0736},
  {n:"평택시 (경기도)",la:36.9921,lo:127.1129},{n:"파주시 (경기도)",la:37.7599,lo:126.7802},{n:"김포시 (경기도)",la:37.6152,lo:126.7156},
  {n:"의정부시 (경기도)",la:37.7381,lo:127.0337},{n:"남양주시 (경기도)",la:37.6360,lo:127.2165},{n:"하남시 (경기도)",la:37.5393,lo:127.2148},
  {n:"광명시 (경기도)",la:37.4786,lo:126.8644},{n:"시흥시 (경기도)",la:37.3800,lo:126.8029},{n:"안산시 (경기도)",la:37.3219,lo:126.8309},
  {n:"과천시 (경기도)",la:37.4292,lo:126.9876},{n:"구리시 (경기도)",la:37.5943,lo:127.1296},{n:"광주시 (경기도)",la:37.4294,lo:127.2551},
  {n:"대전광역시",la:36.3504,lo:127.3845},{n:"세종특별자치시",la:36.4801,lo:127.2890},{n:"청주시 (충북)",la:36.6424,lo:127.4890},
  {n:"천안시 (충남)",la:36.8151,lo:127.1139},{n:"아산시 (충남)",la:36.7898,lo:127.0018},
  {n:"대구광역시",la:35.8714,lo:128.6014},{n:"구미시 (경북)",la:36.1195,lo:128.3446},{n:"포항시 (경북)",la:36.0190,lo:129.3435},{n:"경주시 (경북)",la:35.8562,lo:129.2247},
  {n:"울산광역시",la:35.5384,lo:129.3114},{n:"부산광역시",la:35.1796,lo:129.0756},{n:"해운대구 (부산)",la:35.1631,lo:129.1636},
  {n:"창원시 (경남)",la:35.2279,lo:128.6811},{n:"김해시 (경남)",la:35.2285,lo:128.8894},
  {n:"광주광역시",la:35.1595,lo:126.8526},{n:"전주시 (전북)",la:35.8242,lo:127.1480},{n:"여수시 (전남)",la:34.7604,lo:127.6622},{n:"순천시 (전남)",la:34.9506,lo:127.4872},
  {n:"춘천시 (강원)",la:37.8813,lo:127.7298},{n:"원주시 (강원)",la:37.3422,lo:127.9202},{n:"강릉시 (강원)",la:37.7519,lo:128.8761},
  {n:"제주시 (제주)",la:33.4996,lo:126.5312},{n:"서귀포시 (제주)",la:33.2541,lo:126.5601}
];
function rnWL(){
  wlist.innerHTML="";
  for(var i=0;i<wLocs.length;i++){
    var nm=wLocs[i].name,d=wData[nm];
    var st=d?(" ("+d.tp+"도, "+d.ds+")"):" (날씨 수신 대기)";
    var div=document.createElement("div");div.className="evitem";
    div.innerHTML="<span>"+(i+1)+". "+nm+st+"</span><span class='delb' onclick='delWL("+i+")'>삭제</span>";
    wlist.appendChild(div);
  }
}
function delWL(i){if(wLocs.length<=1)return;wLocs.splice(i,1);svWL();rnWL();fwAll()}
function addLocItem(nm,la,lo){
  var cleanNm=nm.split(" (")[0];
  for(var k=0;k<wLocs.length;k++){if(wLocs[k].name==cleanNm)return}
  wLocs.push({name:cleanNm,lat:la,lon:lo});svWL();rnWL();fwAll();wres.innerHTML="";
}
function srchW(){
  var q=wkw.value.replace(/^\\s+|\\s+$/g,"");if(!q)return;
  wres.innerHTML="";
  var hit=0;
  for(var i=0;i<kCities.length;i++){
    if(kCities[i].n.indexOf(q)!=-1){
      hit++;
      var div=document.createElement("div");div.className="evitem";
      div.innerHTML="<span>"+kCities[i].n+"</span><span style='color:#ff9f0a;font-weight:700'>+ 추가</span>";
      (function(item){div.onclick=function(){addLocItem(item.n,item.la,item.lo)}})(kCities[i]);
      wres.appendChild(div);
    }
  }
  if(hit>0)return;
  wres.innerHTML="<div style='font-size:2.5vw;color:#aaa'>외부 서버 검색 중...</div>";
  var x=new XMLHttpRequest();
  var h=String.fromCharCode(104,116,116,112,115,58,47,47,103,101,111,99,111,100,105,110,103,45,97,112,105,46,111,112,101,110,45,109,101,116,101,111,46,99,111,109,47,118,49,47,115,101,97,114,99,104,63,110,97,109,101,61);
  x.open("GET",h+encodeURIComponent(q)+"&count=5&language=ko&format=json",true);
  x.timeout=4000;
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
          (function(nm,la,lo){div.onclick=function(){addLocItem(nm,la,lo)}})(r.name,r.latitude,r.longitude);
          wres.appendChild(div);
        }
      }catch(e){}
    }
  };
  x.onerror=x.ontimeout=function(){wres.innerHTML="<div style='font-size:2.4vw;color:#ff453a'>구형 기기 보안 제한: 주요 시·군·구 이름으로 검색하세요.</div>"};
  x.send();
}
function wDesc(c){
  if(c==0)return"맑음";if(c<=3)return"구름 조금";if(c==45||c==48)return"안개";
  if((c>=51&&c<=67)||(c>=80&&c<=82))return"비";if((c>=71&&c<=77)||c==85||c==86)return"눈";
  if(c>=95)return"뇌우";return"흐림";
}
function symDesc(sym){
  if(!sym)return"맑음";
  if(sym.indexOf("rain")!=-1||sym.indexOf("sleet")!=-1)return"비";
  if(sym.indexOf("snow")!=-1)return"눈";
  if(sym.indexOf("thunder")!=-1)return"뇌우";
  if(sym.indexOf("fog")!=-1)return"안개";
  if(sym.indexOf("partlycloudy")!=-1||sym.indexOf("fair")!=-1)return"구름 조금";
  if(sym.indexOf("cloudy")!=-1)return"흐림";
  return"맑음";
}
function fwMetNo(loc){
  var x=new XMLHttpRequest();
  var b=String.fromCharCode(104,116,116,112,115,58,47,47,97,112,105,46,109,101,116,46,110,111,47,119,101,97,116,104,101,114,97,112,105,47,108,111,99,97,116,105,111,110,102,111,114,101,99,97,115,116,47,50,46,48,47,99,111,109,112,97,99,116,63,108,97,116,61);
  x.open("GET",b+loc.lat+"&lon="+loc.lon,true);
  x.timeout=5000;
  x.onload=function(){
    if(x.status==200){
      try{
        var j=JSON.parse(x.responseText),ts=j.properties.timeseries[0].data;
        var tp=Math.round(ts.instant.details.air_temperature);
        var sym=ts.next_1_hours?ts.next_1_hours.summary.symbol_code:(ts.next_6_hours?ts.next_6_hours.summary.symbol_code:"");
        var amt=(ts.next_6_hours&&ts.next_6_hours.details)?ts.next_6_hours.details.precipitation_amount:0;
        wData[loc.name]={tp:tp,ds:symDesc(sym),pp:(amt>=0.2?80:0)};
        if(mdw2.style.display=="flex")rnWL();
      }catch(e){}
    }
  };
  x.send();
}
function fwOne(loc){
  var x=new XMLHttpRequest();
  var b=String.fromCharCode(104,116,116,112,115,58,47,47,97,112,105,46,111,112,101,110,45,109,101,116,101,111,46,99,111,109,47,118,49,47,102,111,114,101,99,97,115,116,63,108,97,116,105,116,117,100,101,61);
  var u=b+loc.lat+"&longitude="+loc.lon+"&current=temperature_2m,weather_code&daily=precipitation_probability_max&timezone=auto&forecast_days=1";
  x.open("GET",u,true);
  x.timeout=3500;
  x.onload=function(){
    if(x.status==200){
      try{
        var j=JSON.parse(x.responseText),tp=Math.round(j.current.temperature_2m),wc=j.current.weather_code;
        var pp=(j.daily&&j.daily.precipitation_probability_max)?j.daily.precipitation_probability_max[0]:0;
        wData[loc.name]={tp:tp,ds:wDesc(wc),pp:pp};
        if(mdw2.style.display=="flex")rnWL();
        return;
      }catch(e){}
    }
    fwMetNo(loc);
  };
  x.onerror=x.ontimeout=function(){fwMetNo(loc)};
  x.send();
}
function fwAll(){for(var i=0;i<wLocs.length;i++)fwOne(wLocs[i])}
setTimeout(fwAll,800);setInterval(fwAll,1800000);
function mkWeatherMsg(){
  var msgs=[],needUmb=0,minT=99,maxT=-99;
  for(var i=0;i<wLocs.length;i++){
    var nm=wLocs[i].name,d=wData[nm];
    if(d){
      msgs.push("현재 "+nm+" 날씨는 "+d.ds+", 기온은 "+d.tp+"도입니다.");
      if(d.ds=="비"||d.ds=="눈"||d.ds=="뇌우"||d.pp>=50)needUmb=1;
      if(d.tp<minT)minT=d.tp;if(d.tp>maxT)maxT=d.tp;
    }
  }
  if(!msgs.length)return"";
  var adv="";
  if(needUmb)adv+=" 비나 눈 소식이 있으니 외출 시 우산을 꼭 챙기세요.";
  if(minT<=0)adv+=" 영하의 매서운 추위이니 두꺼운 패딩과 목도리를 착용하세요.";
  else if(minT<=8)adv+=" 쌀쌀한 날씨이니 코트나 따뜻한 자켓을 걸치시는 것이 좋습니다.";
  else if(minT<=16)adv+=" 선선한 날씨이니 가벼운 가디건이나 긴팔 옷차림을 추천합니다.";
  else if(maxT>=28)adv+=" 무더운 날씨이니 시원한 반소매 옷차림이 좋습니다.";
  return" "+msgs.join(" ")+adv;
}
function pNote(f){if(!ac)ac=new(window.AudioContext||window.webkitAudioContext)();if(ac.state=="suspended")ac.resume();var o=ac.createOscillator(),g=ac.createGain();o.type="sine";o.frequency.value=f;g.gain.setValueAtTime(0.001,ac.currentTime);g.gain.exponentialRampToValueAtTime(0.55,ac.currentTime+0.05);g.gain.exponentialRampToValueAtTime(0.0001,ac.currentTime+1.4);o.connect(g);g.connect(ac.destination);o.start();o.stop(ac.currentTime+1.45)}
function stM(){if(pl)return;pl=1;ni=0;vb.innerText="STOP";vb.style.color="#ff9f0a";pNote(nt[0]);tm=setInterval(function(){ni=(ni+1)%nt.length;pNote(nt[ni])},650)}
function spM(){pl=0;if(tm)clearInterval(tm);vb.innerText="BRIEFING";vb.style.color="#96969b"}
function btn(){unlk();if(pl){spM();return}spk()}
function spk(){
  if(!window.speechSynthesis){stM();return}
  var d=new Date(),hr=d.getHours(),wtxt=mkWeatherMsg();
  var gr="좋은 아침입니다.",ed="오늘도 행복한 하루 보내세요.";
  if(hr>=9&&hr<12){gr="활기찬 오전입니다.";ed="오늘도 보람찬 하루 보내세요."}
  else if(hr>=12&&hr<18){gr="편안한 오후입니다.";ed="남은 오후도 즐겁게 보내세요."}
  else if(hr>=18&&hr<22){gr="편안한 저녁입니다.";ed="오늘 하루도 수고 많으셨습니다. 편안한 저녁 보내세요."}
  else if(hr>=22||hr<5){gr="고요한 밤입니다.";ed="오늘 하루도 수고하셨습니다. 평안한 밤 보내세요."}
  var m1=gr+" 현재 "+hr+"시 "+d.getMinutes()+"분입니다."+wtxt+" "+ed;
  var u=new SpeechSynthesisUtterance(m1);
  u.lang="ko-KR";
  u.rate=0.95;
  u.onend=function(){stM()};
  u.onerror=function(){stM()};
  window.speechSynthesis.cancel();
  window.speechSynthesis.speak(u);
}
'''

s = s.replace(old_blk, new_blk)
open("index.html", "w", encoding="utf-8").write(s)

print("WEATHER & TIME GREETING FIXED!")
