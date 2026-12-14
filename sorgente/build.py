import json
s=open("sorgente/src.html").read()
open('index.html','w').write(s.replace('/*PREMI*/[]',json.dumps(json.load(open("sorgente/premi.json")),ensure_ascii=False)))
