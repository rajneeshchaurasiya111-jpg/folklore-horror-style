import numpy as np, cv2, subprocess, re
from analyze_common import *
ref=np.load('/tmp/ref640.npy'); dem=np.load('/tmp/dem640.npy')
def hue(hsv):
    m=hsv[...,1]>60
    if not m.any(): return float('nan')
    a=hsv[...,0][m]*2*np.pi/90
    return float(np.degrees(np.arctan2(np.sin(a).mean(),np.cos(a).mean()))%360/2)
def stats(v,t0,t1,name):
    S=[];V=[];C=[];Lc=[];Lp=[];VG=[];GR=[];H=[]
    for i in range(int(t0*30),int(t1*30),15):
        f=v[i]; hsv=cv2.cvtColor(f,cv2.COLOR_RGB2HSV); g=cv2.cvtColor(f,cv2.COLOR_RGB2GRAY)
        S.append(hsv[...,1].mean()); V.append(g.mean()); C.append(g.std()); H.append(hue(hsv))
        lap=np.abs(cv2.Laplacian(g,cv2.CV_32F)); Lc.append(lap.mean()); Lp.append(np.percentile(lap,90))
        h,w=g.shape; c=g[h//3:2*h//3,w//3:2*w//3].mean()
        e=np.mean([g[:h//8,:w//8].mean(),g[:h//8,-w//8:].mean(),g[-h//8:,:w//8].mean(),g[-h//8:,-w//8:].mean()])
        VG.append(e/max(c,1)); GR.append((g.astype(np.float32)-cv2.GaussianBlur(g,(0,0),1.5)).std())
    print(f"{name:28s} sat {np.mean(S):5.1f} luma {np.mean(V):5.1f} std {np.mean(C):5.1f} lapMean {np.mean(Lc):5.2f} lapP90 {np.mean(Lp):5.1f} vig {np.mean(VG):.2f} hue(cv2 0-179) {np.nanmean(H):5.1f} hfnoise {np.mean(GR):.2f}")
stats(ref,11.6,32.5,'REF all'); stats(dem,0.2,23.5,'DEMO all')
stats(ref,11.6,17.4,'ref two-shot'); stats(ref,19.1,32.5,'ref oldman')
stats(dem,0.2,2.7,'demo yard'); stats(dem,9.2,12.9,'demo night room'); stats(dem,18.4,23,'demo end')
for n,p,ss,t in [('REF',REF,'11','25'),('DEMO',DEMO,'0','24.4')]:
    r=subprocess.run(['ffmpeg','-hide_banner','-ss',ss,'-t',t,'-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    s=r[r.rfind('Summary'):]
    print(n,'LUFS',re.findall(r'I:\s+(-?[\d.]+) LUFS',s),'LRA',re.findall(r'LRA:\s+([\d.]+) LU',s),'peak',re.findall(r'Peak:\s+(-?[\d.]+) dBFS',s))
    raw=subprocess.run(['ffmpeg','-v','quiet','-ss',ss,'-t',t,'-i',p,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.float32); sp=np.abs(np.fft.rfft(a))**2; fr=np.fft.rfftfreq(len(a),1/16000); tot=sp.sum()
    print('  band% 0-100/100-500/500-2k/2k-8k:',[round(100*sp[(fr>=lo)&(fr<hi)].sum()/tot,1) for lo,hi in [(0,100),(100,500),(500,2000),(2000,8000)]])
    fl=800; k=len(a)//fl; rms=np.sqrt((a[:k*fl].reshape(k,fl)**2).mean(1))+1e-9; d=20*np.log10(rms)
    print('  rms dB p10/p50/p95:',[round(float(np.percentile(d,q)),1) for q in (10,50,95)],'quiet(<-50dB)%:',round(100*(d<-50).mean(),1))
