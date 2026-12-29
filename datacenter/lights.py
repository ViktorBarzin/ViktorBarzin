"""Find the small glowing blue lights in each drawing; write their centres to lights.json."""
import json
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

out = {}
HERE = Path(__file__).parent
for scene in ("room", "rack", "town"):
    a = np.asarray(Image.open(HERE / "drawings" / f"{scene}.png").convert("RGB")).astype(int)
    r, b = a[..., 0], a[..., 2]
    lab, _ = ndimage.label(ndimage.binary_dilation((b > 170) & (b - r > 90), iterations=2))
    pts = []
    for i, sl in enumerate(ndimage.find_objects(lab), start=1):
        ys, xs = np.nonzero(lab[sl] == i)
        if 6 <= len(xs) <= 900:
            half = max(sl[1].stop - sl[1].start, sl[0].stop - sl[0].start) // 2
            pts.append([int(sl[1].start + xs.mean()), int(sl[0].start + ys.mean()), half + 3])
    out[scene] = pts
    print(scene, len(pts))
json.dump(out, open(HERE / "lights.json", "w"))
