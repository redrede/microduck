"""Render the Microduck MuJoCo model in a colour scheme, with the RED REDE logo as a decal."""
import os, sys, json
os.environ.setdefault('MUJOCO_GL', 'egl')
import numpy as np, mujoco
from PIL import Image

ROBOT_DIR = '/tmp/mrl/src/mjlab_microduck/robot/microduck'
OUT = '/home/claude/render'

WHITE = '0.93 0.93 0.91 1'
RED = '1 0.03 0.03 1'
GRAY = '0.55 0.56 0.58 1'
DGRAY = '0.30 0.31 0.33 1'
BLACK = '0.10 0.10 0.11 1'
YELLOW = '0.98 0.78 0.05 1'

SCHEMES = {
    'camiseta': {  # red trunk shells = the t-shirt
        'left_shell': RED, 'right_shell': RED,
        'top_head_shell': WHITE, 'bottom_head_shell': RED, 'face_part': WHITE,
        'eye': RED, 'jaw': RED, 'jaw_soft': YELLOW, 'soft_mouth_top': YELLOW,
        'neck_pitch': GRAY, 'neck': GRAY,
        'upper_leg_left': WHITE, 'upper_leg_right': WHITE,
        'leg_left': GRAY, 'leg_right': GRAY, 'hip_l': GRAY,
        'upper_leg_rigidity_plate_left': GRAY, 'upper_leg_rigidity_plate_right': GRAY,
        'ankle_left': GRAY, 'ankle_right': GRAY,
        'foot_left': RED, 'foot_right': RED,
        'sole_left__insert_molding': BLACK, 'sole_right__insert_molding': BLACK,
        'yaw2roll': DGRAY, 'trunk_base': DGRAY, 'power_support': DGRAY,
        'yaw_roll_motion': DGRAY, 'shaft_sleeve': DGRAY,
    },
}
SCHEMES['branco'] = dict(SCHEMES['camiseta'], left_shell=WHITE, right_shell=WHITE)
SCHEMES['final'] = dict(SCHEMES['camiseta'], eye=YELLOW)
SCHEMES['final2'] = dict(SCHEMES['camiseta'], jaw_soft=RED, soft_mouth_top='0.80 0.02 0.02 1')
SCHEMES['amarelo'] = dict(SCHEMES['camiseta'], jaw=YELLOW, eye=YELLOW, jaw_soft='0.93 0.70 0.03 1', soft_mouth_top='0.93 0.70 0.03 1')
SCHEMES['olho_preto'] = dict(SCHEMES['camiseta'], eye=BLACK)
SCHEMES['olho_cinza'] = dict(SCHEMES['camiseta'], eye=GRAY)
SCHEMES['olho_amarelo'] = dict(SCHEMES['camiseta'], eye=YELLOW)
SCHEMES['check'] = dict(SCHEMES['final'], left_shell='1 0 0 0', right_shell='1 0 0 0')


def load_model(scheme, decals):
    xml = open(os.path.join(ROBOT_DIR, 'robot_groundcontact.xml')).read()
    # recolour materials
    import re
    for mesh, rgba in SCHEMES[scheme].items():
        xml = re.sub(rf'(<material name="{re.escape(mesh)}_material" rgba=")[^"]*(")', rf'\g<1>{rgba}\2', xml)
    # pretty scene + decal assets/geoms
    extra_assets = '''
    <texture type="skybox" builtin="gradient" rgb1="0.97 0.97 0.98" rgb2="0.80 0.82 0.86" width="256" height="1536"/>
    <texture type="2d" name="floor" builtin="flat" rgb1="0.90 0.90 0.91" width="64" height="64"/>
    <material name="floor" texture="floor" reflectance="0.08"/>
    <texture type="2d" name="logo" file="%s/logo_%s.png"/>
    <material name="logo" texture="logo" specular="0.5" shininess="0.5"/>
    ''' % (OUT, scheme)
    geoms = ''
    if scheme == 'check':
        for sd in 'LR':
            for part, col in (('corpo', RED), ('letras', WHITE)):
                extra_assets += f'<mesh name="w{sd}{part}" file="{OUT}/inlay/world_{sd}_{part}.stl"/>\n'
                geoms += f'<geom type="mesh" mesh="w{sd}{part}" rgba="{col}" contype="0" conaffinity="0"/>\n'
    for i, dcl in enumerate(decals):
        h = dcl['size'] / 2
        extra_assets += (f'<mesh name="decal{i}" inertia="shell" vertex="-{h} -{h} 0  {h} -{h} 0  {h} {h} 0  -{h} {h} 0" '
                         f'texcoord="0 1  1 1  1 0  0 0" face="0 1 2  0 2 3"/>\n')
        geoms += (f'<geom type="mesh" mesh="decal{i}" material="logo" pos="{dcl["pos"]}" '
                  f'xyaxes="{dcl["xyaxes"]}" contype="0" conaffinity="0"/>\n')
    xml = xml.replace('meshdir="assets"', f'meshdir="{ROBOT_DIR}/assets"')
    xml = xml.replace('</asset>', extra_assets + '</asset>', 1)
    scene = f'''<mujoco model="scene">

  {xml[xml.index('<mujoco'):].split('>',1)[1].rsplit('</mujoco>',1)[0]}
  <visual>
    <headlight diffuse="0.45 0.45 0.45" ambient="0.35 0.35 0.35" specular="0.1 0.1 0.1"/>
    <quality shadowsize="4096"/>
    <global offwidth="1600" offheight="1600"/>
  </visual>
  <worldbody>
    <light pos="0.6 0.4 1.2" dir="-0.5 -0.3 -1" directional="true" diffuse="0.55 0.55 0.55" castshadow="true"/>
    <light pos="-0.5 -0.6 0.8" dir="0.5 0.6 -0.6" directional="true" diffuse="0.25 0.25 0.25" castshadow="false"/>
    <geom name="floor_vis" size="2 2 0.05" type="plane" material="floor"/>
    {geoms}
  </worldbody>
</mujoco>'''
    path = os.path.join(OUT, f'_scene_{scheme}.xml')
    open(path, 'w').write(scene)
    return mujoco.MjModel.from_xml_path(path)


def render(m, name, azimuth, elevation, distance, lookat, w=1100, h=1100):
    d = mujoco.MjData(m)
    mujoco.mj_resetData(m, d)
    d.qpos[2] = 0.12
    for k, v in json.loads(os.environ.get('POSE', '{}')).items():
        d.qpos[int(k)] = v
    mujoco.mj_forward(m, d)
    r = mujoco.Renderer(m, h, w)
    cam = mujoco.MjvCamera()
    cam.azimuth, cam.elevation, cam.distance = azimuth, elevation, distance
    cam.lookat[:] = lookat
    opt = mujoco.MjvOption()
    opt.geomgroup[:] = [1, 0, 1, 0, 0, 0]  # visual meshes only
    r.update_scene(d, cam, opt)
    img = r.render()
    Image.fromarray(img).save(os.path.join(OUT, name))
    return d


if __name__ == '__main__':
    scheme = sys.argv[1]
    decals = json.loads(sys.argv[2]) if len(sys.argv) > 2 else []
    views = json.loads(sys.argv[3]) if len(sys.argv) > 3 else [['front.png', 180, -10, 0.55, [0, 0, 0.17]]]
    m = load_model(scheme, decals)
    for v in views:
        render(m, *v)
    print('ok')
