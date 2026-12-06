import pickle, os, re, sys, json, numpy as np, trimesh, rectpack, zipfile

SRC = '/home/claude/work/out/meshes.pkl'
OUT = sys.argv[1]
BED = 300.0      # K1 Max bed (mm)
MARGIN = 8.0     # keep away from bed edges
GAP = 8.0        # spacing between parts (room for brim/supports)

data = pickle.load(open(SRC, 'rb'))

def clean(n):
    n = re.sub(r'\.(stl|STEP|stp)$', '', n, flags=re.I)
    n = re.sub(r'^(99-|01-|1013)', '', n)
    return n

# Portuguese names, keyed by the base english part name
PT = {
 'top_head_shell': 'cabeca_casco_superior', 'bottom_head_shell': 'cabeca_casco_inferior',
 'jaw': 'mandibula', 'face_part': 'face', 'noenoeil': 'olhos', 'neck_pitch': 'pescoco_pitch',
 'yaw2roll': 'quadril_yaw2roll', 'yaw_roll_motion': 'quadril_yaw_roll_motion',
 'left_shell': 'tronco_casco_esquerdo', 'right_shell': 'tronco_casco_direito',
 'motor_support': 'suporte_motores', 'power_support': 'suporte_bateria',
 'banana_pcb_locker': 'trava_placa_banana', 'hip_l': 'quadril_hip',
 'left_upper_leg': 'coxa_esquerda', 'right_upper_leg': 'coxa_direita', 'leg': 'canela',
 'ankle_left': 'tornozelo_esquerdo', 'ankle_right': 'tornozelo_direito',
 'foot_left': 'pe_esquerdo', 'foot_right': 'pe_direito', 'sole_left': 'sola_esquerda', 'sole_right': 'sola_direita',
 'neck': 'pescoco_placa', 'upper_leg_rigidity_plate': 'coxa_placa_reforco', 'bearing_roll': 'suporte_rolamento',
 'trunk_base': 'tronco_base', 'jaw_soft': 'mandibula_macia_TPU', 'soft_mouth_top': 'bico_macio_TPU',
 '滑轮支架-左右一样': 'patins_suporte_roda', '合体轮胎': 'patins_pneu_TPU',
}
def key(n):
    n = clean(n)
    if re.match(r'^[\u4e00-\u9fff]', n): return n
    n = re.sub(r'[_-]?[一-鿿].*$', '', n)  # drop chinese suffix
    n = re.sub(r'-FT$|-F$', '', n)
    if n.startswith('ankle_right'): n = 'ankle_right'
    return n
def ptname(orig):
    k = key(orig)
    if k in PT: return PT[k]
    for kk in PT:
        if kk in orig: return PT[kk]
    return k

GROUPS = [
 ('placa1_PLA_cabeca',   'PLA', ['top_head_shell','bottom_head_shell','jaw','face_part','noenoeil','neck_pitch']),
 ('placa2_PLA_tronco',   'PLA', ['left_shell','right_shell','motor_support','power_support','banana_pcb_locker','hip_l','yaw2roll','yaw_roll_motion']),
 ('placa3_PLA_pernas',   'PLA', ['left_upper_leg','right_upper_leg','leg','ankle_left','ankle_right','foot_left','foot_right','sole_left','sole_right']),
 ('placa4_PLA_placas_finas_opcional_se_usar_aluminio', 'PLA', ['neck','upper_leg_rigidity_plate','bearing_roll','trunk_base']),
 ('placa5_TPU_bico_e_mandibula', 'TPU', ['jaw_soft','soft_mouth_top']),
 ('opcional_patins_PLA_suportes', 'PLA', ['滑轮支架-左右一样']),
 ('opcional_patins_TPU_pneus', 'TPU', ['合体轮胎']),
]

parts = []
for oid, name, plate, V, F in data:
    m = trimesh.Trimesh(V, F, process=False)
    if key(name) == 'jaw_soft':                # TPU: lay it on its widest flat side (less overhang, no supports in TPU)
        T, _ = m.compute_stable_poses(n_samples=1); m.apply_transform(T[0])
    m.apply_translation(-m.bounds[0])          # sit on z=0, corner at origin
    parts.append(dict(oid=oid, orig=name, key=key(name), pt=ptname(name), mesh=m))

used = set(); summary = []
os.makedirs(os.path.join(OUT, 'STL_pecas_individuais'), exist_ok=True)
counts = {}
for p in parts:
    counts[p['pt']] = counts.get(p['pt'], 0) + 1

for gname, mat, keys in GROUPS:
    sel = [p for p in parts if p['key'] in keys]
    for p in sel: used.add(p['oid'])
    pk = rectpack.newPacker(rotation=True, pack_algo=rectpack.MaxRectsBssf)
    for i, p in enumerate(sel):
        w, d = p['mesh'].extents[:2]
        pk.add_rect(int(np.ceil(w + GAP)) * 10, int(np.ceil(d + GAP)) * 10, rid=i)
    usable = int((BED - 2 * MARGIN + GAP) * 10)
    pk.add_bin(usable, usable)
    pk.pack()
    rects = pk.rect_list()
    if len(rects) != len(sel):
        raise SystemExit(f'{gname}: only {len(rects)}/{len(sel)} parts fit on the bed')
    scene_meshes = []
    for (b, x, y, w, h, rid) in rects:
        p = sel[rid]; m = p['mesh'].copy()
        W, D = m.extents[:2]
        pw, ph = (W + GAP) * 10, (D + GAP) * 10
        rotated = not (abs(int(np.ceil(W + GAP)) * 10 - w) < 1 and abs(int(np.ceil(D + GAP)) * 10 - h) < 1)
        if rotated:
            m.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [0, 0, 1]))
            m.apply_translation(-m.bounds[0])
        m.apply_translation([MARGIN + x / 10 + GAP / 2, MARGIN + y / 10 + GAP / 2, 0])
        scene_meshes.append((p, m))
    # center the whole layout on the bed
    allb = np.vstack([m.bounds for _, m in scene_meshes])
    lo, hi = allb.min(0), allb.max(0)
    shift = [BED / 2 - (lo[0] + hi[0]) / 2, BED / 2 - (lo[1] + hi[1]) / 2, 0]
    sc = trimesh.Scene()
    seen = {}
    for p, m in scene_meshes:
        m.apply_translation(shift)
        n = p['pt']; seen[n] = seen.get(n, 0) + 1
        label = n if counts[n] == 1 else f'{n}_{seen[n]}'
        sc.add_geometry(m, node_name=label, geom_name=label)
        assert m.bounds[0][0] >= 0 and m.bounds[1][0] <= BED and m.bounds[0][1] >= 0 and m.bounds[1][1] <= BED
    sub = 'opcional_patins' if gname.startswith('opcional') else ''
    path = os.path.join(OUT, sub, gname + '.3mf'); os.makedirs(os.path.dirname(path), exist_ok=True)
    sc.export(path)
    hmax = max(m.extents[2] for _, m in scene_meshes)
    summary.append(dict(plate=gname, material=mat, parts=[(p['pt']) for p, _ in scene_meshes], max_height=round(hmax, 1),
                        layout=[(p['pt'], [round(v, 1) for v in m.bounds[0][:2]], [round(v, 1) for v in m.bounds[1][:2]]) for p, m in scene_meshes]))

missing = [p['orig'] for p in parts if p['oid'] not in used]
assert not missing, missing

# individual STLs (one per unique part, quantity in the name)
done = set()
for p in parts:
    if p['pt'] in done: continue
    done.add(p['pt'])
    q = counts[p['pt']]
    sub = 'opcional_patins' if p['pt'].startswith('patins') else ''
    d = os.path.join(OUT, 'STL_pecas_individuais', sub); os.makedirs(d, exist_ok=True)
    p['mesh'].export(os.path.join(d, f"{p['pt']}_x{q}.stl"))

json.dump(summary, open('/home/claude/work/summary.json', 'w'), ensure_ascii=False, indent=1)
for s in summary:
    print(s['plate'], s['material'], len(s['parts']), 'pecas, altura max', s['max_height'])
print('total objetos', len(parts))
