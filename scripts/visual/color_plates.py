"""Group the Microduck parts by colour, pack each colour on a 300 x 300 mm plate and write
3MF files in the Bambu/Orca project layout, with the filament (extruder) set per part.

Filament numbers follow the CFS slots: 1 = cinza, 2 = branco, 3 = preto, 4 = vermelho.
The TPU plate uses filament 1 (fed directly, outside the CFS).
"""
import os, uuid, zipfile, numpy as np, trimesh, rectpack

STL = '/home/claude/work/microduck_K1Max/STL_pecas_individuais'
INLAY = '/home/claude/render/inlay'
OUT = '/home/claude/render/placas_cor'
BED, MARGIN, GAP = 300.0, 8.0, 8.0
CINZA, BRANCO, PRETO, VERMELHO = 1, 2, 3, 4

def stl(name):
    return trimesh.load(f'{STL}/{name}.stl')

def inlay(name):
    return [(trimesh.load(f'{INLAY}/{name}_corpo.stl'), VERMELHO, 'corpo'),
            (trimesh.load(f'{INLAY}/{name}_letras.stl'), BRANCO, 'letras RED REDE')]

# (object name, [(mesh, filament, part name)], copies)
PLATES = {
    'cor1_vermelho_camiseta_e_detalhes': [
        ('tronco_casco_esquerdo', inlay('tronco_casco_esquerdo_x1'), 1),
        ('tronco_casco_direito', inlay('tronco_casco_direito_x1'), 1),
        ('cabeca_casco_inferior', [(stl('cabeca_casco_inferior_x1'), VERMELHO, 'cabeca_casco_inferior')], 1),
        ('mandibula', [(stl('mandibula_x1'), VERMELHO, 'mandibula')], 1),
        ('pe_esquerdo', [(stl('pe_esquerdo_x1'), VERMELHO, 'pe_esquerdo')], 1),
        ('pe_direito', [(stl('pe_direito_x1'), VERMELHO, 'pe_direito')], 1),
    ],
    'cor2_branco_cabeca_e_coxas': [
        ('cabeca_casco_superior', [(stl('cabeca_casco_superior_x1'), BRANCO, 'cabeca_casco_superior')], 1),
        ('face', [(stl('face_x1'), BRANCO, 'face')], 1),
        ('coxa_esquerda', [(stl('coxa_esquerda_x1'), BRANCO, 'coxa_esquerda')], 1),
        ('coxa_direita', [(stl('coxa_direita_x1'), BRANCO, 'coxa_direita')], 1),
    ],
    'cor3_cinza_pernas_e_pescoco': [
        ('canela', [(stl('canela_x2'), CINZA, 'canela')], 2),
        ('tornozelo_esquerdo', [(stl('tornozelo_esquerdo_x1'), CINZA, 'tornozelo_esquerdo')], 1),
        ('tornozelo_direito', [(stl('tornozelo_direito_x1'), CINZA, 'tornozelo_direito')], 1),
        ('quadril_hip', [(stl('quadril_hip_x2'), CINZA, 'quadril_hip')], 2),
        ('pescoco_pitch', [(stl('pescoco_pitch_x1'), CINZA, 'pescoco_pitch')], 1),
    ],
    'cor4_preto_solas_e_internas': [
        ('sola_esquerda', [(stl('sola_esquerda_x1'), PRETO, 'sola_esquerda')], 1),
        ('sola_direita', [(stl('sola_direita_x1'), PRETO, 'sola_direita')], 1),
        ('suporte_motores', [(stl('suporte_motores_x1'), PRETO, 'suporte_motores')], 1),
        ('suporte_bateria', [(stl('suporte_bateria_x1'), PRETO, 'suporte_bateria')], 1),
        ('trava_placa_banana', [(stl('trava_placa_banana_x1'), PRETO, 'trava_placa_banana')], 1),
        ('quadril_yaw2roll', [(stl('quadril_yaw2roll_x2'), PRETO, 'quadril_yaw2roll')], 2),
        ('quadril_yaw_roll_motion', [(stl('quadril_yaw_roll_motion_x1'), PRETO, 'quadril_yaw_roll_motion')], 1),
    ],
    'cor5_TPU_amarelo_bico_mandibula_e_olhos': [
        ('bico_macio', [(stl('bico_macio_TPU_x1'), 1, 'bico_macio')], 1),
        ('mandibula_macia', [(stl('mandibula_macia_TPU_x1'), 1, 'mandibula_macia')], 1),
        ('olhos', [(stl('olhos_x1'), 1, 'olhos')], 1),
    ],
}


def pack(objs):
    """objs: list of (name, parts). Returns list of (name, parts, translation)."""
    items = []
    for name, parts in objs:
        allm = trimesh.util.concatenate([p[0] for p in parts])
        lo, hi = allm.bounds
        items.append((name, parts, lo, hi))
    pk = rectpack.newPacker(rotation=False, pack_algo=rectpack.MaxRectsBssf)
    for i, (_, _, lo, hi) in enumerate(items):
        w, d = hi[0] - lo[0], hi[1] - lo[1]
        pk.add_rect(int(np.ceil((w + GAP) * 10)), int(np.ceil((d + GAP) * 10)), rid=i)
    usable = int((BED - 2 * MARGIN + GAP) * 10)
    pk.add_bin(usable, usable)
    pk.pack()
    placed = {r[5]: (r[1], r[2]) for r in pk.rect_list()}
    assert len(placed) == len(items), f'only {len(placed)}/{len(items)} parts fit'
    out = []
    # centre the whole layout on the bed
    xs = [placed[i][0] / 10 for i in placed]; ys = [placed[i][1] / 10 for i in placed]
    for i, (name, parts, lo, hi) in enumerate(items):
        x, y = placed[i]
        t = np.array([MARGIN + x / 10 + GAP / 2 - lo[0], MARGIN + y / 10 + GAP / 2 - lo[1], -lo[2]])
        out.append((name, parts, t))
    allb = np.array([[t[0] + lo[0], t[1] + lo[1], t[0] + hi[0], t[1] + hi[1]]
                     for (n, p, t), (_, _, lo, hi) in zip(out, items)])
    shift = np.array([BED / 2 - (allb[:, 0].min() + allb[:, 2].max()) / 2,
                      BED / 2 - (allb[:, 1].min() + allb[:, 3].max()) / 2, 0])
    return [(n, p, t + shift) for n, p, t in out]


def mesh_xml(oid, m):
    v = '\n'.join(f'<vertex x="{a:.5f}" y="{b:.5f}" z="{c:.5f}"/>' for a, b, c in m.vertices)
    f = '\n'.join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in m.faces)
    return (f'<object id="{oid}" p:UUID="{uuid.uuid4()}" type="model"><mesh><vertices>\n{v}\n</vertices>'
            f'<triangles>\n{f}\n</triangles></mesh></object>')


def write_3mf(path, layout):
    NS = ('xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
          'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
          'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p"')
    files, res, build, cfg = {}, [], [], []
    gid = 0
    for k, (name, parts, t) in enumerate(layout):
        sub_ids, comps, partcfg = [], [], []
        sub = []
        for j, (m, ext, pname) in enumerate(parts):
            gid += 1
            sid = gid
            sub.append(mesh_xml(sid, m))
            comps.append(f'<component p:path="/3D/Objects/object_{k + 1}.model" objectid="{sid}" '
                         f'p:UUID="{uuid.uuid4()}" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>')
            partcfg.append(f'''    <part id="{sid}" subtype="normal_part">
      <metadata key="name" value="{pname}"/>
      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>
      <metadata key="extruder" value="{ext}"/>
    </part>''')
        files[f'3D/Objects/object_{k + 1}.model'] = (
            f'<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" {NS}>'
            f'<metadata name="BambuStudio:3mfVersion">1</metadata><resources>\n' + '\n'.join(sub) +
            '\n</resources><build/></model>')
        top = 1000 + k
        res.append(f'<object id="{top}" p:UUID="{uuid.uuid4()}" type="model"><components>{"".join(comps)}</components></object>')
        build.append(f'<item objectid="{top}" p:UUID="{uuid.uuid4()}" transform="1 0 0 0 1 0 0 0 1 {t[0]:.4f} {t[1]:.4f} {t[2]:.4f}" printable="1"/>')
        cfg.append(f'''  <object id="{top}">
    <metadata key="name" value="{name}"/>
    <metadata key="extruder" value="{parts[0][1]}"/>
{chr(10).join(partcfg)}
  </object>''')
    files['3D/3dmodel.model'] = (
        f'<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" {NS}>\n'
        '<metadata name="Application">BambuStudio-02.08.02.61</metadata>\n'
        '<metadata name="BambuStudio:3mfVersion">1</metadata>\n'
        '<resources>\n' + '\n'.join(res) + '\n</resources>\n<build>\n' + '\n'.join(build) + '\n</build>\n</model>')
    rels = ''.join(f'<Relationship Target="/{p}" Id="rel-{i + 1}" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>'
                   for i, p in enumerate(p for p in files if p.startswith('3D/Objects')))
    files['3D/_rels/3dmodel.model.rels'] = ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships '
                                           'xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' + rels + '</Relationships>')
    files['_rels/.rels'] = ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                            '<Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    files['[Content_Types].xml'] = ('<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                                    '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                                    '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>'
                                    '<Default Extension="png" ContentType="image/png"/></Types>')
    files['Metadata/model_settings.config'] = ('<?xml version="1.0" encoding="UTF-8"?>\n<config>\n' + '\n'.join(cfg) + '\n</config>\n')
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        for p, s in files.items():
            z.writestr(p, s)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    COL = {1: '#8c8f94', 2: '#ececE8', 3: '#1a1a1c', 4: '#ff0808'}
    fig, axs = plt.subplots(1, len(PLATES), figsize=(5 * len(PLATES), 5.4))
    for ax, (pname, objs) in zip(axs, PLATES.items()):
        expanded = []
        for name, parts, n in objs:
            for c in range(n):
                expanded.append((f'{name}_{c + 1}' if n > 1 else name, [(p[0].copy(), p[1], p[2]) for p in parts]))
        layout = pack(expanded)
        write_3mf(f'{OUT}/{pname}.3mf', layout)
        hmax = 0
        for name, parts, t in layout:
            for m, ext, _ in parts:
                mm = m.copy(); mm.apply_translation(t)
                hmax = max(hmax, mm.bounds[1][2])
                col = '#f7c70d' if pname.startswith('cor5') else COL[ext]
                for tri in mm.vertices[mm.faces][mm.face_normals[:, 2] > 0.3][::3]:
                    ax.fill(tri[:, 0], tri[:, 1], color=col, ec='none')
        ax.add_patch(plt.Rectangle((0, 0), BED, BED, fill=False, ec='#888'))
        ax.set_xlim(-5, 305); ax.set_ylim(-5, 305); ax.set_aspect('equal'); ax.axis('off')
        ax.set_title(f'{pname}\n{len(layout)} peças, altura {hmax:.0f} mm', fontsize=10)
        print(pname, len(layout), 'parts, max h', round(hmax, 1))
    fig.savefig(f'{OUT}/previa_placas_cor.png', dpi=70, bbox_inches='tight')
