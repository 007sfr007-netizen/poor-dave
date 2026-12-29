"""Dense check sheet: python3 kit/kareler.py episodes/ep004.py en /tmp/out   -> /tmp/out0.jpg ... (one frame every 0.35 s)"""
import sys,os,cv2,numpy as np
f,l,o=sys.argv[1:4]; sys.argv=[f]; src=open(f,encoding='utf-8').read(); i=src.rindex(' Ep('); src=src[:i]+' E_=Ep('+src[i+4:].replace('.main()','')
g={'__name__':'__main__','__file__':os.path.abspath(f)}; exec(compile(src,f,'exec'),g); E=g['E_']; E.time(l); q=[]
for i,d in enumerate(E.D):
    for t in np.arange(.03,d,.35): q.append(cv2.resize(np.frombuffer(bytes(E.frame(i,int(t*30)).get_data()),np.uint8).reshape(1920,1080,4)[:,:,:3],(225,400),interpolation=cv2.INTER_AREA))
for k in range(0,len(q),40): r=q[k:k+40]; r+=[r[0]*0]*(-len(r)%10); cv2.imwrite(f'{o}{k//40}.jpg',np.vstack([np.hstack(r[j:j+10]) for j in range(0,len(r),10)])); print(f'{o}{k//40}.jpg')
