import json,sys
fr=json.load(open('quelle/fragen.json'))
fr=[fr[str(i)] for i in range(5)]
fr[4][9]=fr[4][9].replace('Was sind -Teilchen','Was sind α-Teilchen')
shell=open('quelle/shell.html').read()
content=open('quelle/content.js').read()
out=shell.replace('/*CONTENT*/',content).replace('/*FRAGEN*/',json.dumps(fr,ensure_ascii=False))
open(sys.argv[1],'w').write(out)
