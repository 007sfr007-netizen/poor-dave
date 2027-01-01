"""Contact sheet of a story folder: python3 ../../kit/sayfa.py <out.jpg> [step] [t0 t1]   (run in megerse/hikayeNNN after build.py)"""
import sys,json,io,os
sys.path.insert(0,os.getcwd())
from render import page,shot
from playwright.sync_api import sync_playwright
from PIL import Image
D=json.load(open('lines.json'))['D'];st=float(sys.argv[2]) if len(sys.argv)>2 else 2;a=float(sys.argv[3]) if len(sys.argv)>3 else .3;b=float(sys.argv[4]) if len(sys.argv)>4 else D
ts=[];x=a
while x<b: ts.append(round(x,2));x+=st
with sync_playwright() as p:
    pg=page(p);I=[Image.open(io.BytesIO(shot(pg,f'draw({t})'))).resize((324,576)) for t in ts]
n=6;S=Image.new('RGB',(324*n,576*((len(I)+n-1)//n)))
for i,m in enumerate(I): S.paste(m,(i%n*324,i//n*576))
S.save(sys.argv[1]);print(ts)
