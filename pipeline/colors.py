"""Colours. colors.py px <frame> <x> <y> [<x> <y> ...]   -> exact colour at points (3x3 px mean), POINTS coords
           colors.py pal <frame> [x y w h] [k]            -> k-means palette of the region (default whole frame, k=8)"""
import sys, cv2, numpy as np
import os; W=os.environ.get('DS_WORK','./work'); SC=float(os.environ.get('DS_SCALE','3'))
def hx(b,g,r): return '#%02X%02X%02X'%(int(round(r)),int(round(g)),int(round(b)))
mode=sys.argv[1]; img=cv2.imread('%s/full/f_%05d.jpg'%(W,int(sys.argv[2])))
if mode=='px':
    v=[float(t) for t in sys.argv[3:]]
    for i in range(0,len(v),2):
        x,y=int(v[i]*SC),int(v[i+1]*SC); p=img[max(0,y-1):y+2,max(0,x-1):x+2].reshape(-1,3).mean(0)
        print('(%g,%g) %s'%(v[i],v[i+1],hx(*p)))
else:
    a=sys.argv[3:]; k=8
    if len(a)>=4: x,y,w,h=[int(float(t)*SC) for t in a[:4]]; img=img[y:y+h,x:x+w]; a=a[4:]
    if a: k=int(a[0])
    px=img.reshape(-1,3).astype(np.float32); px=px[np.random.RandomState(0).choice(len(px),min(len(px),60000),replace=False)]
    _,lab,cen=cv2.kmeans(px,k,None,(cv2.TERM_CRITERIA_EPS+cv2.TERM_CRITERIA_MAX_ITER,30,0.5),3,cv2.KMEANS_PP_CENTERS)
    cnt=np.bincount(lab.ravel(),minlength=k)
    for i in np.argsort(cnt)[::-1]: print('%s %5.1f%%'%(hx(*cen[i]),100*cnt[i]/len(px)))
