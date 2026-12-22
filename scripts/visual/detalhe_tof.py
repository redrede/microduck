"""Where the ToF sensor goes: finished head from the front + back of the face with camera and ToF boards."""
import os
os.environ.setdefault('MUJOCO_GL', 'egl')
import numpy as np, mujoco, trimesh
from shapely.geometry import box, Point
from shapely.ops import unary_union
from PIL import Image
S = '/home/claude/work/microduck_K1Max/STL_pecas_individuais/'
T = '/home/claude/render/tof/'
# --- boards in face print coordinates (mm)
px, py = 66.33, 23.83
o = unary_union([box(px-7.85, py-4.9, px+7.85, py+4.9), Point(px-9.9, py).buffer(2.9), Point(px+9.9, py).buffer(2.9),
                 box(px-9.9, py-2.9, px+9.9, py+2.9)])
for s in (-9.9, 9.9): o = o.difference(Point(px+s, py).buffer(1.45))
for i in range(6): o = o.difference(Point(px-6.35+2.54*i, py-3.6).buffer(.5))
tof = trimesh.creation.extrude_polygon(o, 1.6); tof.apply_translation([0, 0, 4.35])
pads = trimesh.util.concatenate([trimesh.creation.annulus(.5, .95, 1.75, transform=trimesh.transformations.translation_matrix([px-6.35+2.54*i, py-3.6, 5.15])) for i in range(6)])
chip = trimesh.creation.box([6.4, 3, 1.7], transform=trimesh.transformations.translation_matrix([px, py+2, 3.5]))
c = box(43.83-12.5, 23.83-12, 43.83+12.5, 23.83+12)
c = unary_union([c])
for sx in (-6.75, 6.75):
    for sy in (-10.5, 10.5): c = c.difference(Point(43.83+sx, 23.83+sy).buffer(1.1))
cam = trimesh.creation.extrude_polygon(c, 1.2); cam.apply_translation([0, 0, 8.05])
def scr(x, y, z, r=2.0):
    return trimesh.creation.cylinder(r, 1.4, transform=trimesh.transformations.translation_matrix([x, y, z+.7]))
sc = trimesh.util.concatenate([scr(px-9.9, py, 5.95), scr(px+9.9, py, 5.95)] + [scr(43.83+sx, 23.83+sy, 9.25, 1.8) for sx in (-6.75, 6.75) for sy in (-10.5, 10.5)])
face = trimesh.load(S+'face_x1.stl')
eye = trimesh.load(S+'olhos_x1.stl'); eye.apply_translation([43.83-15, 23.83-15, -9.5])
parts = dict(face=(face, '.93 .93 .92 1'), eye=(eye, '.98 .78 .05 1'), tof=(tof, '.05 .45 .30 1'), pads=(pads, '.85 .7 .3 1'), chip=(chip, '.08 .08 .08 1'),
             cam=(cam, '.13 .13 .15 .62'), sc=(sc, '.6 .6 .62 1'))

lens = trimesh.util.concatenate([trimesh.creation.cylinder(7, 15, transform=trimesh.transformations.translation_matrix([43.83, 23.83, .5])),
                                 trimesh.creation.cylinder(8.5, 6, transform=trimesh.transformations.translation_matrix([43.83, 23.83, 5]))])
glass = trimesh.creation.cylinder(4.6, .4, transform=trimesh.transformations.translation_matrix([43.83, 23.83, -7.1]))
parts = dict(face=(face, '.93 .93 .92 1'), eye=(eye, '.98 .78 .05 1'), tof=(tof, '.05 .45 .30 1'), pads=(pads, '.9 .75 .3 1'), chip=(chip, '.06 .06 .06 1'),
             cam=(cam, '.13 .13 .15 .62'), sc=(sc, '.6 .6 .62 1'), lens=(lens, '.09 .09 .1 1'), glass=(glass, '.2 .25 .4 1'))
M = np.array([[1, 0, 0, -43.83], [0, 0, 1, -55.5], [0, -1, 0, 43.83], [0, 0, 0, 1.]])   # print frame -> CAD frame of face_part
names = []
for n, (q, col) in parts.items():
    q = q.copy(); q.apply_transform(M); q.apply_scale(.001); q.export(T+'rep_'+n+'.stl'); names.append((n, col))
ass = ''.join(f'<mesh name="rep_{n}" file="{T}rep_{n}.stl"/>' for n, _ in names)
geo = lambda extra: ''.join(f'<geom type="mesh" mesh="rep_{n}" rgba="{c}" contype="0" conaffinity="0" group="2" mass="0" {extra}/>' for n, c in names)
# back view of the face alone
xml = f'''<mujoco><visual><global offwidth="1600" offheight="1200"/><headlight ambient=".34 .34 .34" diffuse=".3 .3 .3" specular=".1 .1 .1"/><quality shadowsize="4096"/></visual>
<asset><texture type="skybox" builtin="flat" rgb1=".96 .96 .97" rgb2=".96 .96 .97" width="64" height="64"/>{ass}</asset>
<worldbody><light pos=".1 .3 .3" dir="-.25 -.8 -.7" diffuse=".32 .32 .32"/><body>{geo('')}</body></worldbody></mujoco>'''.replace('mass="0"', '')
m = mujoco.MjModel.from_xml_string(xml); d = mujoco.MjData(m); mujoco.mj_forward(m, d)
r = mujoco.Renderer(m, 900, 1500); c_ = mujoco.MjvCamera(); c_.lookat[:] = [0, -.047, .0215]; c_.distance = .098; c_.azimuth, c_.elevation = 270, -20
r.update_scene(d, c_); Image.fromarray(r.render()).save(T+'tras.png')
# head with the replica face
import re
x = open('_scene_final.xml').read()
line = re.search(r'<geom[^>]*mesh="face_part"[^>]*/>', x).group(0)
pose = ' '.join(re.search(k+r'="[^"]*"', line).group(0) for k in ('pos', 'quat'))
for n in ('face_part', 'eye', 'flash_lens'): x = re.sub(r'<geom[^>]*mesh="%s"[^>]*/>' % n, '', x)
cut = x.index('<!-- Part face_part -->')
x = x[:cut] + geo(pose).replace('mass="0"', 'mass="0.0001"') + x[cut:]
x = x.replace('</asset>', ass+'</asset>', 1)
open('_scene_tof.xml', 'w').write(x)
m = mujoco.MjModel.from_xml_path('_scene_tof.xml'); d = mujoco.MjData(m); d.qpos[2] = .12; mujoco.mj_forward(m, d)
r = mujoco.Renderer(m, 900, 1100); opt = mujoco.MjvOption(); opt.geomgroup[:] = [1, 0, 1, 0, 0, 0]
c_ = mujoco.MjvCamera(); c_.azimuth, c_.elevation, c_.distance = 184, -4, .175; c_.lookat[:] = [.06, 0, .243]
r.update_scene(d, c_, opt); Image.fromarray(r.render()).save(T+'frente.png')
