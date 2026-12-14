s = open("index.html", "r", encoding="utf-8").read()

old_spk = s[s.find("function spk()"):s.find("function stP()")]
new_spk = '''function spk(){
  if(!window.speechSynthesis){stM();return}
  var d=new Date(),hr=d.getHours(),wtxt=mkWeatherMsg();
  var gr="고요한 밤입니다.",ed="오늘 하루도 수고하셨습니다. 평안한 밤 보내세요.";
  if(hr>=4&&hr<9){gr="좋은 아침입니다.";ed="오늘도 행복한 하루 보내세요."}
  else if(hr>=9&&hr<12){gr="활기찬 오전입니다.";ed="오늘도 보람찬 하루 보내세요."}
  else if(hr>=12&&hr<17){gr="편안한 오후입니다.";ed="남은 오후도 즐겁게 보내세요."}
  else if(hr>=17&&hr<20){gr="편안한 저녁입니다.";ed="오늘 하루도 수고 많으셨습니다. 편안한 저녁 보내세요."}
  var m1=gr+" 현재 "+hr+"시 "+d.getMinutes()+"분입니다."+wtxt+" "+ed;
  var u=new SpeechSynthesisUtterance(m1);u.lang="ko-KR";u.rate=0.95;u.onend=function(){stM()};u.onerror=function(){stM()};
  window.speechSynthesis.cancel();window.speechSynthesis.speak(u);
}
'''

open("index.html", "w", encoding="utf-8").write(s.replace(old_spk, new_spk))
print("GREETING HOURS UPDATED!")
