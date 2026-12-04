"""Motion summary from the precomputed all-frame metrics. motion.py <start> <end>
Prints per frame: time, mad (mean abs diff vs previous frame, 0-255), chg% (share of pixels that changed), bbox of change (POINTS).
mad<0.3 = frame is static. Spikes = cuts or fast moves."""
import sys, json
import os; W=os.environ.get('DS_WORK','./work')
m=json.load(open(W+'/metrics.json')); pts=[float(t) for t in open(W+'/pts.txt')]
for r in m[int(sys.argv[1]):int(sys.argv[2])+1]:
    print(r['f'],'%.3f'%pts[r['f']],r['mad'],'%.1f%%'%(100*r['chg']),r.get('bbox','-'))
