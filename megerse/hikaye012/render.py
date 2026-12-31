import sys,base64,subprocess,os
from playwright.sync_api import sync_playwright
def page(p):
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);pg=br.new_page(viewport=dict(width=1080,height=1920))
    pg.on('pageerror',lambda e:print('ERR',e));pg.goto('file://'+os.path.abspath('p.html'))
    pg.evaluate("Promise.all(['700 40px Caveat','400 40px Anton','800 40px Montserrat','600 40px Montserrat','500 40px Montserrat','700 40px Montserrat'].map(f=>document.fonts.load(f,'aşığİ')))");return pg
def shot(pg,js): return base64.b64decode(pg.evaluate("()=>{%s;return C.toDataURL('image/jpeg',.93).split(',')[1]}"%js))
if __name__=='__main__':
    with sync_playwright() as p:
        pg=page(p)
        if sys.argv[1]=='stills':
            for s in sys.argv[2:]: open(f'st_{s}.jpg','wb').write(shot(pg,'cover()' if s=='cover' else f'draw({s})'))
        else:
            a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
            ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','18','-preset','veryfast','-threads','1','tmp_'+o],stdin=subprocess.PIPE)
            for i in range(a,b): ff.stdin.write(shot(pg,f'draw({i/30})'))
            ff.stdin.close()
            if ff.wait()==0: os.rename('tmp_'+o,o);print('ok',o)
