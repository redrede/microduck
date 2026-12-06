"""Vectorise the white RED REDE lettering of the logo PNG into shapely polygons (unit: logo px)."""
import numpy as np
from PIL import Image
from skimage import measure
from shapely.geometry import Polygon
from shapely.ops import unary_union
import pickle, sys

SRC = '/mnt/user-data/uploads/66c8cbdf-image.png'
UP = 12

im = Image.open(SRC).convert('RGB')
w, h = im.size
big = im.resize((w * UP, h * UP), Image.BICUBIC)
a = np.asarray(big).astype(float)
# white text: high green & blue (red bg has g,b ~0)
white = (a[:, :, 1] + a[:, :, 2]) / 2
mask = white > 128
# drop the off-white corners outside the red square
m = 14 * UP
mask[:m, :] = mask[:m, :] & False
mask[-m:, :] = False
mask[:, :m] = False
mask[:, -m:] = False

contours = measure.find_contours(mask.astype(float), 0.5)
polys = []
for c in contours:
    if len(c) < 20:
        continue
    p = Polygon(np.c_[c[:, 1], -c[:, 0]] / UP)  # x right, y up, logo px
    if p.area < 4:
        continue
    polys.append(p.buffer(0))
# even-odd: letters with counters (R, D, E has none) -> symmetric difference
shape = None
for p in sorted(polys, key=lambda p: -p.area):
    shape = p if shape is None else shape.symmetric_difference(p)
shape = shape.simplify(0.08)
minx, miny, maxx, maxy = shape.bounds
print('bounds px', [round(v, 1) for v in shape.bounds], 'letters', len(getattr(shape, 'geoms', [shape])))
pickle.dump(shape, open('/home/claude/render/logo_text.pkl', 'wb'))

# preview
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(5, 5))
for g in getattr(shape, 'geoms', [shape]):
    x, y = g.exterior.xy; ax.fill(x, y, color='k')
    for i in g.interiors:
        x, y = i.xy; ax.fill(x, y, color='w')
ax.set_aspect('equal'); ax.axis('off')
fig.savefig('/tmp/logo_vec.png', dpi=80, bbox_inches='tight')
