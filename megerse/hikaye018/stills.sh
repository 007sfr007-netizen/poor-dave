# st.sh dir [times]: build + contact sheets
cd /home/claude/w/$1; shift; { cat ../bas.js ../insan.js sahne.js init.js ../son.js; } > scenes.js; python3 build.py; rm -f st_*.jpg sheet*.jpg
python3 - "$@" <<'P'
import json,sys,subprocess
d=json.load(open('lines.json'));ts=sys.argv[1:] or [str(round(l['s']+l['end']*f,2)) for l in d['L'] for f in ((.22,.62,.97) if l['end']>2 else (.3,.9))]
open('ts','w').write(' '.join(ts));subprocess.run(['python3','render.py','stills']+ts)
fs=[f'st_{x}.jpg' for x in ts]
for i in range(0,len(fs),10): subprocess.run(['montage','-label','%f']+fs[i:i+10]+['-tile','5x2','-geometry','400x711+4+4',f'sheet{i//10}.jpg'])
P
ls sheet*
