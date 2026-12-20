"""Renders the illustrated assembly steps of the Microduck manual.

For each step: an 'assembled' image (parts already mounted in light gray, the new parts in
their real colours) and an 'exploded' image (new parts pulled apart from where they go).
"""
import os, sys, json
os.environ.setdefault('MUJOCO_GL', 'egl')
import numpy as np, mujoco
from PIL import Image

OUT = '/home/claude/render/manual'
os.makedirs(OUT, exist_ok=True)
m = mujoco.MjModel.from_xml_path('/home/claude/render/_scene_final.xml')
d = mujoco.MjData(m)
d.qpos[2] = 0.12
mujoco.mj_forward(m, d)

def body(name):
    return mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, name)

def meshname(g):
    return mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_MESH, m.geom_dataid[g]) if m.geom_type[g] == 7 else ''

VIS = [g for g in range(m.ngeom) if m.geom_group[g] == 2 and m.geom_type[g] == 7]
FLOOR = [g for g in range(m.ngeom) if m.geom_type[g] == 0]
DECALS = [g for g in range(m.ngeom) if m.geom_bodyid[g] == 0 and meshname(g).startswith('decal')]
base_rgba = {g: (m.mat_rgba[m.geom_matid[g]].copy() if m.geom_matid[g] >= 0 else m.geom_rgba[g].copy()) for g in VIS + DECALS}
for g in VIS:
    m.geom_matid[g] = -1
orig_pos = m.geom_pos.copy()

def geoms_of(bodies, include=None, exclude=()):
    ids = [body(b) for b in bodies]
    out = []
    for g in VIS:
        if m.geom_bodyid[g] in ids:
            mn = meshname(g)
            if include and not any(mn.startswith(i) for i in include):
                continue
            if any(mn.startswith(e) for e in exclude):
                continue
            out.append(g)
    return out

SHELLS = ('left_shell', 'right_shell')
STEPS = [
    dict(id='01_tronco', g=lambda: geoms_of(['trunk_base'], exclude=SHELLS), az=150, el=-25),
    dict(id='02_quadril_yaw', g=lambda: geoms_of(['yaw2roll']), az=120, el=-15),
    dict(id='03_quadril_roll', g=lambda: geoms_of(['hip_l']), az=120, el=-10),
    dict(id='04_coxa', g=lambda: geoms_of(['upper_leg_left']), az=110, el=-5),
    dict(id='05_canela', g=lambda: geoms_of(['leg_left']), az=110, el=-5),
    dict(id='06_tornozelo_pe', g=lambda: geoms_of(['ankle_left']), az=120, el=-15),
    dict(id='07_perna_direita', g=lambda: geoms_of(['yaw2roll_2', 'hip_l_2', 'upper_leg_right', 'leg_right', 'ankle_right']), az=230, el=-12, explode=0.035),
    dict(id='08_pescoco', g=lambda: geoms_of(['cable_guide']), az=140, el=-20),
    dict(id='09_pescoco_pitch', g=lambda: geoms_of(['neck_pitch']), az=140, el=-20),
    dict(id='10_cabeca_yaw', g=lambda: geoms_of(['yaw_bearing_surface']), az=140, el=-25),
    dict(id='11_cabeca', g=lambda: geoms_of(['bottom_head_shell']), az=150, el=-20),
    dict(id='12_mandibula', g=lambda: geoms_of(['jaw']), az=160, el=-10),
    dict(id='13_cascos_tronco', g=lambda: geoms_of(['trunk_base'], include=SHELLS), az=150, el=-12, decals=True),
]
DONE_GRAY = np.array([0.78, 0.80, 0.84, 0.28])
renderer = mujoco.Renderer(m, 900, 1200)
opt = mujoco.MjvOption()
opt.geomgroup[:] = [1, 0, 1, 0, 0, 0]

def bbox(gs):
    pts = []
    for g in gs:
        mid = m.geom_dataid[g]
        v = m.mesh_vert[m.mesh_vertadr[mid]:m.mesh_vertadr[mid] + m.mesh_vertnum[mid]]
        w = v @ d.geom_xmat[g].reshape(3, 3).T + d.geom_xpos[g]
        pts += [w.min(0), w.max(0)]
    pts = np.array(pts)
    return pts.min(0), pts.max(0)

def shot(name, lookat, dist, az, el):
    cam = mujoco.MjvCamera()
    cam.azimuth, cam.elevation, cam.distance = az, el, dist
    cam.lookat[:] = lookat
    renderer.update_scene(d, cam, opt)
    Image.fromarray(renderer.render()).save(os.path.join(OUT, name), quality=88)

for g in FLOOR:
    m.geom_rgba[g] = [0, 0, 0, 0]
    m.geom_matid[g] = -1
done = []
meta = []
for i, st in enumerate(STEPS):
    new = st['g']()
    # colours: done -> gray, new -> real colour, future -> hidden
    for g in VIS:
        m.geom_rgba[g] = DONE_GRAY if g in done else (base_rgba[g] if g in new else [0, 0, 0, 0])
    for g in DECALS:
        m.geom_rgba[g] = base_rgba[g] if st.get('decals') else [0, 0, 0, 0]
    m.geom_pos[:] = orig_pos
    mujoco.mj_forward(m, d)
    lo, hi = bbox(new)
    c_new = (lo + hi) / 2
    if done:
        alo, ahi = bbox(done + new)
    else:
        alo, ahi = lo, hi
    look = (alo + ahi) / 2 * 0.5 + c_new * 0.5
    size = max(np.linalg.norm(ahi - alo), 0.08)
    shot(f'{st["id"]}_montado.jpg', look, size * 1.25, st['az'], st['el'])
    # exploded: push new parts away from the already-built assembly
    ref = (bbox(done)[0] + bbox(done)[1]) / 2 if done else c_new
    out_dir = c_new - ref
    if np.linalg.norm(out_dir) < 1e-3:
        out_dir = np.array([0, 0, 1.0])
    out_dir /= np.linalg.norm(out_dir)
    k = st.get('explode', 0.05)
    for g in new:
        spread = d.geom_xpos[g] - c_new
        w = out_dir * k + spread * st.get('spread', 1.6)
        R = d.xmat[m.geom_bodyid[g]].reshape(3, 3)
        m.geom_pos[g] = orig_pos[g] + R.T @ w
    for g in DECALS:
        m.geom_rgba[g] = [0, 0, 0, 0]
    mujoco.mj_forward(m, d)
    elo, ehi = bbox(done + new) if done else bbox(new)
    esize = max(np.linalg.norm(ehi - elo), 0.1)
    shot(f'{st["id"]}_explodido.jpg', (elo + ehi) / 2, esize * 1.15, st['az'], st['el'])
    m.geom_pos[:] = orig_pos
    meta.append(dict(id=st['id'], parts=sorted(set(meshname(g) for g in new))))
    done += new
    print(st['id'], len(new))

# hero shot, all colours
for g in VIS:
    m.geom_rgba[g] = base_rgba[g]
for g in DECALS:
    m.geom_rgba[g] = base_rgba[g]
mujoco.mj_forward(m, d)
shot('00_pato_completo.jpg', [0, 0, 0.15], 0.42, 150, -12)
json.dump(meta, open(os.path.join(OUT, 'steps.json'), 'w'), indent=1)
