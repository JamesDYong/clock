s = open("index.html", "r", encoding="utf-8").read()

# 1. SETTING 버튼 및 오디오 대기 배지 추가
s = s.replace('<div class="vb" id="vb" onclick="btn()">BRIEFING</div>', '<div class="vb" id="vb" onclick="btn()">BRIEFING</div><div class="vb" id="sb2" onclick="opW()">SETTING</div>')
s = s.replace('<div class="dt" id="dt"></div>', '<div id="aud_tip" onclick="unlk()" style="margin-top:2vh;font-size:2.4vw;color:#ff9f0a;background:#1c1c20;padding:0.6vw 2vw;border-radius:1.2vw">터치하여 아침 알람 소리 활성화</div><div class="dt" id="dt"></div>')

# 2. 날씨 설정 + JSON 백업 통합 모달 추가
w_modal = '''<div class="md" id="mdw2">
  <div class="mbx" style="max-height:88vh;overflow-y:auto">
    <div style="font-size:3.2vw;font-weight:700;color:#ff9f0a">날씨 지역 & 데이터 백업 설정</div>
    <div class="sel"><input type="text" id="wkw" placeholder="지역명 (예: 고양, 성남)" style="width:45vw"><div class="ok" onclick="srchW()" style="padding:1.5vw 3vw">검색</div></div>
    <div class="evlist" id="wres" style="max-height:14vh"></div>
    <div style="font-size:2.4vw;color:#aaa;width:75vw;text-align:left">등록된 날씨 지역 (최소 1개 유지)</div>
    <div class="evlist" id="wlist" style="max-height:15vh"></div>
    <div style="font-size:2.4vw;color:#aaa;width:75vw;text-align:left;margin-top:1vw">설정·기념일 JSON 백업 (호스트 이전용)</div>
    <div class="sel">
      <div class="ok" onclick="expJ()" style="padding:1.2vw 2.5vw;font-size:2.6vw;background:#2c2c30;color:#fff">백업 내보내기</div>
      <div class="ok" onclick="impJ()" style="padding:1.2vw 2.5vw;font-size:2.6vw;background:#2c2c30;color:#fff">백업 불러오기</div>
    </div>
    <textarea id="jbox" placeholder="내보내기 시 백업 코드가 표시되며, 붙여넣기 후 불러오기를 누르세요." style="width:72vw;height:10vh;background:#111;color:#0a84ff;border:1px solid #333;border-radius:1vw;font-size:2.2vw;padding:1vw"></textarea>
    <div class="ok" onclick="mdw2.style.display='none'" style="background:#444;color:#fff">닫기</div>
  </div>
</div>'''
s = s.replace('<input type="file"', w_modal + '\n<input type="file"')

# 3. 오르골 볼륨 보강 (0.25 -> 0.55)
s = s.replace("0.25,ac.currentTime", "0.55,ac.currentTime")

# 4. 다중 지역 날씨 + 옷차림·우산 추천 + 오디오 잠금해제 + JSON Export/Import 엔진 교체
old_fw_spk = s[s.find("function fw()"):s.find("function stP()")]
new_fw_spk = '''var wLocs=[],wData={},audOk=0;
try{var swl=localStorage.getItem("wlocs");if(swl)wLocs=JSON.parse(swl)}catch(e){}
if(!wLocs.length){wLocs=[{name:"고양시",lat:37.6584,lon:126.8320}]}
function svWL(){try{localStorage.setItem("wlocs",JSON.stringify(wLocs))}catch(e){}}
function unlk(){
  if(!ac)ac=new(window.AudioContext||window.webkitAudioContext)();
  if(ac.state=="suspended")ac.resume();
  if(window.speechSynthesis){var u0=new SpeechSynthesisUtterance("");window.speechSynthesis.speak(u0)}
  audOk=1;if(aud_tip)aud_tip.style.display="none";
}
function expJ(){
  var obj={at:localStorage.getItem("at")||"07:00",evs:evs,wlocs:wLocs};
  jbox.value=JSON.stringify(obj);jbox.select();
}
function impJ(){
  try{
    var obj=JSON.parse(jbox.value);
    if(obj.at){localStorage.setItem("at",obj.at);var p=obj.at.split(":");ah=Number(p[0]);am=Number(p[1]);tb.innerText=obj.at}
    if(obj.evs&&obj.evs.length){evs=obj.evs;svEv();if(vm)rnCal()}
    if(obj.wlocs&&obj.wlocs.length){wLocs=obj.wlocs;svWL();rnWL();fwAll()}
    u();alert("복원 완료!");
  }catch(e){alert("올바른 JSON 백업 코드를 붙여넣으세요.")}
}
function opW(){wres.innerHTML="";wkw.value="";jbox.value="";rnWL();mdw2.style.display="flex"}
function rnWL(){
  wlist.innerHTML="";
  for(var i=0;i<wLocs.length;i++){
    var div=document.createElement("div");div.className="evitem";
    div.innerHTML="<span>"+(i+1)+". "+wLocs[i].name+"</span><span class='delb' onclick='delWL("+i+")'>삭제</span>";
    wlist.appendChild(div);
  }
}
function delWL(i){if(wLocs.length<=1)return;wLocs.splice(i,1);svWL();rnWL();fwAll()}
function srchW(){
  var q=wkw.value.replace(/^\\s+|\\s+$/g,"");if(!q)return;
  wres.innerHTML="<div style='font-size:2.5vw;color:#aaa'>검색 중...</div>";
  var x=new XMLHttpRequest();
  x.open("GET","https://open-meteo.com"+encodeURIComponent(q)+"&count=5&language=ko&format=json",true);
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
function wDesc(c){
  if(c==0)return"맑음";if(c<=3)return"구름 조금";if(c==45||c==48)return"안개";
  if((c>=51&&c<=67)||(c>=80&&c<=82))return"비";if((c>=71&&c<=77)||c==85||c==86)return"눈";
  if(c>=95)return"뇌우";return"흐림";
}
function fwOne(loc){
  var x=new XMLHttpRequest();
  var u="https://open-meteo.com"+loc.lat+"&longitude="+loc.lon+"&current=temperature_2m,weather_code&daily=precipitation_probability_max&timezone=auto&forecast_days=1";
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
function fwAll(){for(var i=0;i<wLocs.length;i++)fwOne(wLocs[i])}
fwAll();setInterval(fwAll,1800000);
function mkWeatherMsg(){
  var msgs=[],needUmb=0,minT=99,maxT=-99;
  for(var i=0;i<wLocs.length;i++){
    var nm=wLocs[i].name,d=wData[nm];
    if(d){
      msgs.push("오늘 "+nm+" 날씨는 "+d.ds+", 현재 기온은 "+d.tp+"도입니다.");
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
  var d=new Date(),wtxt=mkWeatherMsg();
  var m1="좋은 아침입니다. 현재 "+d.getHours()+"시 "+d.getMinutes()+"분입니다."+wtxt+" 오늘도 행복한 하루 보내세요.";
  var u=new SpeechSynthesisUtterance(m1);
  u.lang="ko-KR";
  u.rate=0.95;
  u.onend=function(){stM()};
  u.onerror=function(){stM()};
  window.speechSynthesis.cancel();
  window.speechSynthesis.speak(u);
}
'''
s = s.replace(old_fw_spk, new_fw_spk)

open("index.html", "w", encoding="utf-8").write(s)
print("HV-PHASE 1 & 2 PATCH COMPLETE!")
