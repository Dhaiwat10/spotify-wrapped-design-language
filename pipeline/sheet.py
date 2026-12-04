"""contact sheets. sheet.py <frames_dir> <out_prefix> <start> <end> <step> <cols> <rows> <thumb_w>"""
import sys, os, cv2, numpy as np
d,out,start,end,step,cols,rows,tw=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:9])
pts=[float(x) for x in open(os.path.join(os.path.dirname(d.rstrip('/')),'pts.txt'))]
idx=list(range(start,end+1,step)); per=cols*rows; lab=16
_h,_w=cv2.imread(os.path.join(d,'f_%05d.jpg'%start)).shape[:2]; th=int(tw*_h/_w)
for s in range(0,len(idx),per):
    part=idx[s:s+per]
    sheet=np.full((rows*(th+lab),cols*tw,3),30,np.uint8)
    for k,f in enumerate(part):
        img=cv2.imread(os.path.join(d,'f_%05d.jpg'%f))
        if img is None: continue
        img=cv2.resize(img,(tw,th),interpolation=cv2.INTER_AREA)
        r,c=divmod(k,cols); y=r*(th+lab); x=c*tw
        sheet[y+lab:y+lab+th,x:x+tw]=img
        cv2.putText(sheet,'%d %.2fs'%(f,pts[f]),(x+2,y+12),cv2.FONT_HERSHEY_SIMPLEX,0.38,(255,255,255),1,cv2.LINE_AA)
    p='%s_%05d_%05d.jpg'%(out,part[0],part[-1]); cv2.imwrite(p,sheet,[cv2.IMWRITE_JPEG_QUALITY,82]); print(p)
