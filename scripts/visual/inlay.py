"""Embed the RED REDE lettering (white) into the outer face of both trunk shells (red).

The shells print lying on their outer face, so the lettering sits in the first layers,
against the build plate. Writes shell (with the letters cut out) + letters as separate STLs.
"""
import pickle, numpy as np, trimesh
from shapely import affinity
from shapely.geometry import Polygon

STL = '/home/claude/work/microduck_K1Max/STL_pecas_individuais'
OUT = '/home/claude/render/inlay'
DEPTH = 0.6          # 3 layers of 0.2 mm
TEXT_H = 20.0        # lettering height, mm
MARGIN = 2.5

import os; os.makedirs(OUT, exist_ok=True)
text = pickle.load(open('/home/claude/render/logo_text.pkl', 'rb'))
align = pickle.load(open('/home/claude/render/align.pkl', 'rb'))

for side, name, right_world in [('L', 'tronco_casco_esquerdo_x1', np.array([-1., 0, 0])),
                                 ('R', 'tronco_casco_direito_x1', np.array([1., 0, 0]))]:
    shell = trimesh.load(f'{STL}/{name}.stl')
    T = align[side]
    Rm = T[:3, :3]
    assert np.linalg.det(Rm) > 0.99
    u = Rm @ right_world          # reading direction, in print frame
    v = Rm @ np.array([0, 0, 1.])  # up, in print frame
    u[2] = v[2] = 0
    u /= np.linalg.norm(u); v /= np.linalg.norm(v)
    # flat outer face region at the bed
    sec = shell.section(plane_origin=[0, 0, 0.1], plane_normal=[0, 0, 1])
    p2, M = sec.to_2D()
    face = p2.polygons_full[0]
    face = affinity.affine_transform(face, [M[0, 0], M[0, 1], M[1, 0], M[1, 1], M[0, 3], M[1, 3]])
    inner = face.buffer(-MARGIN)
    # text in (u, v) coords, centred, scaled to TEXT_H
    minx, miny, maxx, maxy = text.bounds
    s = TEXT_H / (maxy - miny)
    t = affinity.translate(text, -(minx + maxx) / 2, -(miny + maxy) / 2)
    t = affinity.scale(t, s, s, origin=(0, 0))
    c = np.array(face.centroid.coords[0])
    # map (a, b) -> c + a*u + b*v
    txt = affinity.affine_transform(t, [u[0], v[0], u[1], v[1], c[0], c[1]])
    for k in range(40):
        if inner.contains(txt):
            break
        t = affinity.scale(t, 0.97, 0.97, origin=(0, 0))
        txt = affinity.affine_transform(t, [u[0], v[0], u[1], v[1], c[0], c[1]])
    tb = t.bounds
    print(side, 'text', round(tb[2] - tb[0], 1), 'x', round(tb[3] - tb[1], 1), 'mm; fits:', inner.contains(txt))
    prism = trimesh.util.concatenate([trimesh.creation.extrude_polygon(g, DEPTH + 0.2) for g in getattr(txt, 'geoms', [txt])])
    prism.apply_translation([0, 0, -0.2])
    letters = trimesh.boolean.intersection([shell, prism], engine='manifold')
    body = trimesh.boolean.difference([shell, prism], engine='manifold')
    print('  letters vol', round(letters.volume, 1), 'body watertight', body.is_watertight, 'letters watertight', letters.is_watertight)
    body.export(f'{OUT}/{name}_corpo.stl')
    letters.export(f'{OUT}/{name}_letras.stl')
