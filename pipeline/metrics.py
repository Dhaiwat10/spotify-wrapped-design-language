"""Per-frame metrics for EVERY frame: inter-frame diff, changed-area, palette histogram.
Usage: metrics.py <frames_dir> <out.json>
"""
import sys, os, json, glob
import numpy as np, cv2
from concurrent.futures import ProcessPoolExecutor

def load(p):
    return cv2.imread(p, cv2.IMREAD_COLOR)

def quant_hist(img):
    # 4 bits/channel histogram -> top 6 bins as (hex, share)
    small = img[::2, ::2]
    q = (small >> 4).astype(np.int32)
    idx = (q[..., 2] << 8) | (q[..., 1] << 4) | q[..., 0]  # r,g,b
    cnt = np.bincount(idx.ravel(), minlength=4096)
    top = np.argsort(cnt)[::-1][:6]
    tot = cnt.sum()
    out = []
    for t in top:
        if cnt[t] == 0: break
        mask = idx == t
        mean = small[mask].mean(axis=0)  # b,g,r
        out.append(["#%02x%02x%02x" % (int(round(mean[2])), int(round(mean[1])), int(round(mean[0]))), round(float(cnt[t] / tot), 4)])
    return out

def chunk(args):
    paths, prev_path = args
    res = []
    prev = load(prev_path) if prev_path else None
    for p in paths:
        img = load(p)
        rec = {"f": int(os.path.basename(p)[2:7])}
        if prev is not None:
            d = cv2.absdiff(img, prev).max(axis=2)
            rec["mad"] = round(float(d.mean()), 3)
            ch = d > 12
            rec["chg"] = round(float(ch.mean()), 4)
            if ch.any():
                ys, xs = np.where(ch)
                rec["bbox"] = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]
        else:
            rec["mad"] = 0.0; rec["chg"] = 0.0
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        rec["sat"] = round(float(hsv[..., 1].mean()), 1)
        rec["val"] = round(float(hsv[..., 2].mean()), 1)
        rec["pal"] = quant_hist(img)
        res.append(rec)
        prev = img
    return res

if __name__ == "__main__":
    d, out = sys.argv[1], sys.argv[2]
    paths = sorted(glob.glob(os.path.join(d, "f_*.jpg")))
    n = 12
    size = (len(paths) + n - 1) // n
    jobs = []
    for i in range(0, len(paths), size):
        jobs.append((paths[i:i + size], paths[i - 1] if i > 0 else None))
    with ProcessPoolExecutor(n) as ex:
        parts = list(ex.map(chunk, jobs))
    recs = [r for p in parts for r in p]
    json.dump(recs, open(out, "w"))
    print(len(recs), "frames")
