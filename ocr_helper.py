import sys, json
from rapidocr import RapidOCR
e = RapidOCR()
r = e(sys.argv[1])
out=[]
if r.txts:
    for box, txt, score in zip(r.boxes, r.txts, r.scores):
        xs=[p[0] for p in box]; ys=[p[1] for p in box]
        out.append({"x":float(min(xs)),"y":float(min(ys)),"x2":float(max(xs)),"y2":float(max(ys)),"text":txt,"score":float(score)})
print(json.dumps(out, ensure_ascii=False))
