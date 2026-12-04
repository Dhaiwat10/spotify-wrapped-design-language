"""Per-frame numbers for one region, to read animation curves exactly.
track.py <start> <end> <x> <y> <w> <h> [thr]   (region in POINTS)
Prints per frame: time, mean luma (0-255), 'ink' = share of region pixels differing from the region's
median colour by > thr (default 40), ink bbox x0,y0,x1,y1 and centroid cx,cy in POINTS (frame coords),
mean colour of ink pixels. Use it for: fade (ink colour/luma ramps), slide (centroid/bbox moves), scale (bbox grows),
count-up digits, progress-bar width. Then fit the curve yourself (linear / ease-out / spring overshoot)."""
import sys, cv2, numpy as np
import os; W=os.environ.get('DS_WORK','./work'); SC=float(os.environ.get('DS_SCALE','3'))
pts=[float(t) for t in open(W+'/pts.txt')]
a,b=int(sys.argv[1]),int(sys.argv[2]); x,y,w,h=[int(float(v)*SC) for v in sys.argv[3:7]]; thr=float(sys.argv[7]) if len(sys.argv)>7 else 40
print('frame time luma ink% bbox(x0,y0,x1,y1) centroid(cx,cy) inkcolor')
for f in range(a,b+1):
    im=cv2.imread('%s/full/f_%05d.jpg'%(W,f))[y:y+h,x:x+w].astype(np.float32)
    med=np.median(im.reshape(-1,3),axis=0); d=np.abs(im-med).max(axis=2); m=d>thr
    luma=(0.114*im[...,0]+0.587*im[...,1]+0.299*im[...,2]).mean()
    if m.sum()>4:
        ys,xs=np.where(m); c=im[m].mean(0)
        s='%.1f,%.1f,%.1f,%.1f  %.1f,%.1f  #%02X%02X%02X'%((x+xs.min())/SC,(y+ys.min())/SC,(x+xs.max())/SC,(y+ys.max())/SC,(x+xs.mean())/SC,(y+ys.mean())/SC,int(c[2]),int(c[1]),int(c[0]))
    else: s='-'
    print('%d %.3f %.1f %.2f %s'%(f,pts[f],luma,100*m.mean(),s))
