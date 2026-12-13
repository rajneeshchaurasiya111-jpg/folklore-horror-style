"""QA gate: python3 scripts/qa_check.py video.mp4 [--crop 1280:720:160:0]
Prints measured metrics + PASS/FAIL vs reference ranges (see DIFF_LOG.md, skills/*.md). Exit 1 if any FAIL."""
import sys, subprocess, numpy as np, cv2
FPS=12   # same unit as scripts/analyze_full.py (full-reference numbers)
def decode(p, crop=None, w=320, h=180, fps=FPS):
    vf=(f"crop={crop}," if crop else "")+f"fps={fps},scale={w}:{h}"
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',vf,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,h,w,3)
def metrics(v):
    g=np.array([cv2.GaussianBlur(cv2.cvtColor(f,cv2.COLOR_RGB2GRAY),(0,0),2) for f in v]).astype(np.float32)
    d=np.abs(np.diff(g,axis=0)).mean((1,2)); h=np.array([cv2.calcHist([f],[0],None,[16],[0,256]) for f in g.astype(np.uint8)]).squeeze()
    h=h/h.sum(1,keepdims=True); hd=0.5*np.abs(np.diff(h,axis=0)).sum(1)
    med=np.median(d); cuts=[i for i in range(len(d)) if (d[i]>5 or hd[i]>0.2)]
    cuts=[c for k,c in enumerate(cuts) if k==0 or c-cuts[k-1]>=FPS//2]
    n=len(v); sec=n/FPS; V=v[::FPS//2]
    G=[cv2.cvtColor(f,cv2.COLOR_RGB2GRAY) for f in V]
    vig=np.mean([np.mean([g_[:22,:40].mean(),g_[:22,-40:].mean(),g_[-22:,:40].mean(),g_[-22:,-40:].mean()])/max(g_[60:120,107:213].mean(),1) for g_ in G])
    hold=np.median(d)  # typical between-cut motion
    return dict(sec=sec,cuts=len(cuts),avg_shot=sec/(len(cuts)+1),hold_motion=float(hold),luma=float(np.mean([g_.mean() for g_ in G])),
                std=float(np.mean([g_.std() for g_ in G])),vig=float(vig),sat=float(np.mean([cv2.cvtColor(f,cv2.COLOR_RGB2HSV)[...,1].mean() for f in V])))
RANGES={'avg_shot':(2.6,4.0,'s  (full ref 3.15, median 2.83)'),'hold_motion':(0.25,0.7,'12fps gray diff (full ref median 0.44)'),'luma':(30,80,'(ref 36-76)'),'std':(25,50,'(ref 29-43)'),'vig':(0.15,0.65,'corner/center (ref 0.15-0.63)'),'sat':(95,150,'(ref 99-146)')}
if __name__=='__main__':
    crop=sys.argv[sys.argv.index('--crop')+1] if '--crop' in sys.argv else None
    m=metrics(decode(sys.argv[1],crop)); bad=0
    for k,(lo,hi,note) in RANGES.items():
        ok=lo<=m[k]<=hi; bad+=not ok; print(f"{'PASS' if ok else 'FAIL'} {k:12s} {m[k]:7.2f}  allowed {lo}-{hi} {note}")
    print('cuts',m['cuts'],'duration %.1fs'%m['sec']); sys.exit(1 if bad else 0)
