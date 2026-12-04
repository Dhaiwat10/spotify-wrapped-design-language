"""Full-res view of one or more frames, optionally cropped.
zoom.py <out.jpg> <frame>[,<frame>...] [x y w h]   (x,y,w,h in POINTS = 402x874 space; full-res is 3x)
Multiple frames are placed side by side, labelled."""
import sys, cv2, numpy as np
import os; W=os.environ.get('DS_WORK','./work'); SC=float(os.environ.get('DS_SCALE','3'))
out=sys.argv[1]; frames=[int(f) for f in sys.argv[2].split(',')]
box=[int(float(v)*SC) for v in sys.argv[3:7]] if len(sys.argv)>=7 else None
tiles=[]
for f in frames:
    img=cv2.imread('%s/full/f_%05d.jpg'%(W,f))
    if box: x,y,w,h=box; img=img[y:y+h,x:x+w]
    img=cv2.copyMakeBorder(img,28,0,0,6,cv2.BORDER_CONSTANT,value=(30,30,30))
    cv2.putText(img,'f%d'%f,(4,21),cv2.FONT_HERSHEY_SIMPLEX,0.7,(255,255,255),2,cv2.LINE_AA)
    tiles.append(img)
sheet=np.hstack(tiles)
m=max(sheet.shape[:2])
if m>4000: s=4000/m; sheet=cv2.resize(sheet,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
cv2.imwrite(out,sheet,[cv2.IMWRITE_JPEG_QUALITY,92]); print(out,sheet.shape[1],'x',sheet.shape[0])
