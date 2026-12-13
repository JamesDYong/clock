s = open("index.html", "r", encoding="utf-8").read()
old = s[s.find(".b.cal{"):s.find("</style>")]
new = ".b.cal{gap:2vw}.b.cal .c{width:32vw;height:36vw;font-size:12vw;letter-spacing:-0.4vw}.b.cal .h,.b.cal .f{width:32vw;height:18vw}.b.cal #dc,.b.cal #dc .h,.b.cal #dc .f{width:24.5vw}.b.cal .t i,.b.cal .ft i,.b.cal .bt i,.b.cal .fb i{height:36vw;line-height:36vw}.b.cal .bt i,.b.cal .fb i{-webkit-transform:translateY(-18vw);transform:translateY(-18vw)}.b.cal .ap{font-size:2.8vw;top:2vw;left:2.4vw}"
s = s.replace(old, new)
open("index.html", "w", encoding="utf-8").write(s)
print("ASYMMETRIC WIDTH OK!")
