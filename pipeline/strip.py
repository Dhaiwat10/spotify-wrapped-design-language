"""Filmstrip of ONE region across consecutive frames (for reading motion/easing frame by frame).
strip.py <out.jpg> <start> <end> <step> <x> <y> <w> <h> [cols]   (region in POINTS, 402x874 space)"""
import sys, cv2, numpy as np
import os; W=os.environ.get('DS_WORK','./work'); SC=float(os.environ.get('DS_SCALE','3'))
out=sys.argv[1]; a,b,st=map(int,sys.argv[2:5]); x,y,w,h=[int(float(v)*SC) for v in sys.argv[5:9]]
cols=int(sys.argv[9]) if len(sys.argv)>9 else 12
fr=list(range(a,b+1,st)); tiles=[]
tw=max(60,min(w,1900//cols)); sc=tw/w; th=int(h*sc)
for f in fr:
    img=cv2.imread('%s/full/f_%05d.jpg'%(W,f))[y:y+h,x:x+w]
    img=cv2.resize(img,(tw,th),interpolation=cv2.INTER_AREA)
    img=cv2.copyMakeBorder(img,14,0,0,2,cv2.BORDER_CONSTANT,value=(30,30,30))
    cv2.putText(img,str(f),(2,11),cv2.FONT_HERSHEY_SIMPLEX,0.36,(255,255,255),1,cv2.LINE_AA); tiles.append(img)
rows=[]
for i in range(0,len(tiles),cols):
    r=tiles[i:i+cols]
    while len(r)<cols: r.append(np.full_like(tiles[0],30))
    rows.append(np.hstack(r))
sheet=np.vstack(rows); cv2.imwrite(out,sheet,[cv2.IMWRITE_JPEG_QUALITY,88]); print(out,sheet.shape[1],'x',sheet.shape[0],len(fr),'frames')
