s = open("clock.html", "r", encoding="utf-8").read()
s = s.replace("104,116,116,112,58", "104,116,116,112,115,58")
db_code = '''function dbO(cb){try{var rq=indexedDB.open("hvDB",1);rq.onupgradeneeded=function(e){e.target.result.createObjectStore("st")};rq.onsuccess=function(e){cb(e.target.result)}}catch(e){}}
dbO(function(db){var tx=db.transaction("st","readonly").objectStore("st").get("ps");tx.onsuccess=function(e){if(e.target.result&&e.target.result.length){ps=e.target.result;im.src=ps[0];if(ps.length>1)stP()}}});
function opM()'''
s = s.replace("function opM()", db_code)
s = s.replace("if(ps.length>1)stP();return}", 'if(ps.length>1)stP();dbO(function(db){db.transaction("st","readwrite").objectStore("st").put(ps,"ps")});return}')
open("index.html", "w", encoding="utf-8").write(s)
print("GITHUB INDEX READY!")
