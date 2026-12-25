import json,re
s=open("sorgente/src.html").read()
ver=re.search(r'mate-stelle-v(\d+)',open("sw.js").read()).group(1)
s=s.replace('/*PREMI*/[]',json.dumps(json.load(open("sorgente/premi.json")),ensure_ascii=False)).replace('/*VER*/0',ver)
open('index.html','w').write(s)
