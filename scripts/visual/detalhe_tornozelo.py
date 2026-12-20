"""Close-up of the shin + ankle servo + foot (left leg) for the manual."""
import os
os.environ.setdefault('MUJOCO_GL', 'egl')
import numpy as np, mujoco
from PIL import Image

OUT = '/home/claude/render/manual'
m = mujoco.MjModel.from_xml_path('/home/claude/render/_scene_final.xml')
d = mujoco.MjData(m); d.qpos[2] = 0.12; mujoco.mj_forward(m, d)
bid = lambda n: mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, n)
mesh = lambda g: mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_MESH, m.geom_dataid[g]) if m.geom_type[g] == 7 else ''
keep = {bid('leg_left'), bid('ankle_left')}
VIS = [g for g in range(m.ngeom) if m.geom_group[g] == 2 and m.geom_type[g] == 7]
for g in range(m.ngeom):
    if m.geom_type[g] != 7 or m.geom_bodyid[g] not in keep or m.geom_group[g] != 2:
        if m.geom_group[g] in (0, 2):
            m.geom_rgba[g] = [0, 0, 0, 0]; m.geom_matid[g] = -1
mujoco.mj_forward(m, d)
for g in VIS:
    if m.geom_bodyid[g] in keep:
        print(g, m.geom_bodyid[g], mesh(g), np.round(d.geom_xpos[g], 3))
orig = m.geom_pos.copy()
r = mujoco.Renderer(m, 900, 1200)
opt = mujoco.MjvOption(); opt.geomgroup[:] = [1, 0, 1, 0, 0, 0]

def shot(name, look, dist, az, el):
    cam = mujoco.MjvCamera(); cam.azimuth, cam.elevation, cam.distance = az, el, dist
    cam.lookat[:] = look; r.update_scene(d, cam, opt)
    Image.fromarray(r.render()).save(os.path.join(OUT, name), quality=90)
    return cam

import sys
az = float(sys.argv[1]) if len(sys.argv) > 1 else 120
el = float(sys.argv[2]) if len(sys.argv) > 2 else -15
c = np.mean([d.geom_xpos[g] for g in VIS if m.geom_bodyid[g] in keep], axis=0)
shot('det_tornozelo_montado.jpg', c, 0.17, az, el)
# exploded: ankle/foot down, bearing sideways (+y), servo stays with shin
for g in VIS:
    if m.geom_bodyid[g] == bid('ankle_left'):
        w = np.array([0, 0, -0.035])
        if mesh(g) == 'bearing_f6700':
            w = w + np.array([0, 0.035, 0.0]) * np.sign(d.geom_xpos[g][1] - c[1] or 1)
        R = d.xmat[m.geom_bodyid[g]].reshape(3, 3)
        m.geom_pos[g] = orig[g] + R.T @ w
mujoco.mj_forward(m, d)
shot('det_tornozelo_explodido.jpg', c + np.array([0, 0, -0.015]), 0.2, az, el)
