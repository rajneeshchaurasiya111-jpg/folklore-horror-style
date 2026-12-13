"""Full-reference analysis: cuts, shot lengths, push-in, caption chunks. python3 scripts/analyze_full.py /tmp/full_ref.mp4"""
import sys, subprocess, numpy as np, cv2, json
P=sys.argv[1]; W,H,FPS=160,90,12
raw=subprocess.run(['ffmpeg','-v','error','-i',P,'-vf',f'fps={FPS},scale={W}:{H}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
v=np.frombuffer(raw,np.uint8).reshape(-1,H,W).astype(np.float32); n=len(v); print('frames',n,'sec',n/FPS)
g=np.array([cv2.GaussianBlur(f,(0,0),1.2) for f in v])
d=np.abs(np.diff(g,axis=0)).mean((1,2))
h=np.array([np.histogram(f,bins=16,range=(0,256))[0] for f in g],float); h/=h.sum(1,keepdims=True); hd=0.5*np.abs(np.diff(h,axis=0)).sum(1)
cand=[i for i in range(len(d)) if (d[i]>5 or hd[i]>0.2)]
cuts=[]
for i in cand:
    if not cuts or i-cuts[-1]>=FPS//2: cuts.append(i)
t=np.array(cuts)/FPS; shots=np.diff(np.r_[0,t,n/FPS])
print('cuts',len(cuts),'avg shot %.2f median %.2f p10 %.2f p90 %.2f max %.1f'%(shots.mean(),np.median(shots),*np.percentile(shots,[10,90]),shots.max()))
print('shot-length histogram <1.5s %d | 1.5-3 %d | 3-5 %d | 5-8 %d | >8 %d'%tuple(int(((shots>=a)&(shots<b)).sum()) for a,b in [(0,1.5),(1.5,3),(3,5),(5,8),(8,1e9)]))
# between-cut motion
mask=np.ones(len(d),bool)
for c in cuts: mask[max(0,c-1):c+2]=False
print('between-cut motion median %.3f mean %.3f p90 %.3f'%(np.median(d[mask]),d[mask].mean(),np.percentile(d[mask],90)))
# per-shot push-in via ECC-free scale: ORB on higher-res sample frames
cap=cv2.VideoCapture(P); fps=cap.get(cv2.CAP_PROP_FPS)
orb=cv2.ORB_create(1000); bf=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True)
def getf(t):
    cap.set(cv2.CAP_PROP_POS_FRAMES,int(t*fps)); ok,f=cap.read(); return cv2.cvtColor(cv2.resize(f,(640,360)),cv2.COLOR_BGR2GRAY) if ok else None
bounds=[0]+list(t)+[n/FPS]; rates=[]
for a,b in zip(bounds[:-1],bounds[1:]):
    if b-a<2.0: continue
    fa,fb=getf(a+0.3),getf(b-0.3)
    ka,da=orb.detectAndCompute(fa,None); kb,db=orb.detectAndCompute(fb,None)
    if da is None or db is None: continue
    m=bf.match(da,db)
    if len(m)<20: continue
    pa=np.float32([ka[x.queryIdx].pt for x in m]); pb=np.float32([kb[x.trainIdx].pt for x in m])
    M,inl=cv2.estimateAffinePartial2D(pa,pb,method=cv2.RANSAC,ransacReprojThreshold=3)
    if M is None or inl.sum()<25: continue
    s=float(np.hypot(M[0,0],M[1,0])); rates.append((s-1)*100/(b-a-0.6))
rates=np.array(rates); print('push-in %%/s over %d shots: median %.2f mean %.2f p10 %.2f p90 %.2f ; share with |rate|<0.2: %.0f%%'%(len(rates),np.median(rates),rates.mean(),*np.percentile(rates,[10,90]),100*(np.abs(rates)<0.2).mean()))
json.dump(dict(cuts=[round(x,2) for x in t.tolist()]),open('/tmp/full_cuts.json','w'))
# caption: bright text in bottom band, chunk durations/width
cap.set(cv2.CAP_PROP_POS_FRAMES,0); rows=[]; i=0
cw=[];ys=[]; on=False; chunks=[]; start=0
step=2
while True:
    ok,f=cap.read()
    if not ok: break
    if i%step==0:
        Hh,Ww=f.shape[:2]; y0=int(Hh*.78); gr=cv2.cvtColor(f[y0:,:],cv2.COLOR_BGR2GRAY); m=gr>225
        has=m.sum()>400*(Hh*Ww)/(720*1280)
        if has:
            yy,xx=np.where(m); w=(xx.max()-xx.min())/Ww; top=(yy.min()+y0)/Hh; bot=(yy.max()+y0)/Hh
            if not on: on=True; start=i/fps; cw=[];ys=[]
            cw.append(w); ys.append((top,bot))
        elif on:
            on=False; chunks.append((start,i/fps,float(np.median(cw)),float(np.median([y[0] for y in ys])),float(np.median([y[1] for y in ys]))))
    i+=1
chunks=[c for c in chunks if c[1]-c[0]>0.2 and c[2]>0.05]
dur=np.array([c[1]-c[0] for c in chunks]); wid=np.array([c[2] for c in chunks])
print('caption chunks',len(chunks),'dur median %.2fs p10 %.2f p90 %.2f | width(frac of 1280) median %.2f p90 %.2f | top y median %.3f bottom y median %.3f'%(np.median(dur),*np.percentile(dur,[10,90]),np.median(wid),np.percentile(wid,90),np.median([c[3] for c in chunks]),np.median([c[4] for c in chunks])))
