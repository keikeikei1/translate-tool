import sys, json
import numpy as np
from PIL import Image
from rapidocr import RapidOCR

e = RapidOCR()
path = sys.argv[1]
r = e(path)
img = np.array(Image.open(path).convert("RGB"))
gray = img.mean(axis=2)
out = []
if r.txts:
    for box, txt, score in zip(r.boxes, r.txts, r.scores):
        xs = [p[0] for p in box]; ys = [p[1] for p in box]
        out.append({"x": float(min(xs)), "y": float(min(ys)),
                    "x2": float(max(xs)), "y2": float(max(ys)),
                    "text": txt, "score": float(score)})


def split_box(b, ratio=0.6):
    x, y, x2, y2 = (int(b[k]) for k in ("x", "y", "x2", "y2"))
    h = y2 - y
    crop = gray[y:y2, x:x2].astype(int)
    if crop.size == 0:
        return [b]
    ink = np.abs(crop - np.median(crop)) > 40
    ink[ink.mean(axis=1) > 0.8] = False
    cols = np.where(ink.any(axis=0) & (ink.mean(axis=0) < 0.9))[0]
    if len(cols) == 0:
        return [b]
    cut = np.where(np.diff(cols) > ratio * h)[0]
    starts = np.r_[cols[0], cols[cut + 1]]
    ends = np.r_[cols[cut], cols[-1]] + 1
    if len(starts) == 1:
        return [b]
    return [{**b, "x": float(x + int(s)), "x2": float(x + int(e))}
            for s, e in zip(starts, ends)]


final = []
for b in out:
    parts = split_box(b)
    if len(parts) > 1:
        kept = []
        for p in parts:
            crop = img[int(p["y"]):int(p["y2"]), int(p["x"]):int(p["x2"])]
            rr = e(crop)
            if rr.txts:
                p["text"] = " ".join(rr.txts)
                kept.append(p)
        final += kept if kept else [b]
    else:
        final.append(b)
print(json.dumps(final, ensure_ascii=False))
