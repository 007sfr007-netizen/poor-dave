python3 build.py && python3 - <<'P'
import json
d=json.load(open('lines.json'));T={l['k']:l for l in d['L']};import subprocess
ts=[]
for l in d['L']:
    ts+= [round(l['s']+l['end']*f,2) for f in ((.3,.9) if l['k'] not in 'f' else (.2,.5,.7,.95))]
print(ts);subprocess.run(['python3','render.py','stills']+list(map(str,ts)))
fs=[f'st_{x}.jpg' for x in ts];n=8
for i in range(0,len(fs),n): subprocess.run(['montage']+fs[i:i+n]+['-tile','4x2','-geometry','480x853+4+4',f'sheet{i//n}.jpg'])
P
