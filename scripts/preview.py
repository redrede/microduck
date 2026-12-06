import trimesh, glob, os, sys, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
files = sorted(glob.glob(sys.argv[1] + '/placa*.3mf'))
fig, axes = plt.subplots(2, 3, figsize=(15, 10.5))
for ax, f in zip(axes.flat, files):
    s = trimesh.load(f)
    tpu = 'TPU' in os.path.basename(f)
    for i, (name, g) in enumerate(sorted(s.geometry.items())):
        T = s.graph.get(name)[0] if name in s.graph.nodes else None
        m = g.copy()
        if T is not None: m.apply_transform(T)
        tri = m.vertices[m.faces][:, :, :2]
        ax.add_collection(PolyCollection(tri, facecolors='#e8a33d' if tpu else '#4a7fb5', edgecolors='none', alpha=0.9))
        c = m.bounds.mean(0)
        ax.text(c[0], m.bounds[1][1] + 3, name.replace('_', ' '), ha='center', va='bottom', fontsize=6.5)
    ax.add_patch(plt.Rectangle((0, 0), 300, 300, fill=False, lw=1.5, color='#333'))
    ax.set_xlim(-5, 305); ax.set_ylim(-5, 305); ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([])
    hmax = max(g.extents[2] for g in s.geometry.values())
    t = os.path.basename(f)[:-4].replace('_', ' ')
    ax.set_title(f"{t}\n{len(s.geometry)} peças · altura máx {hmax:.0f} mm", fontsize=9)
for ax in list(axes.flat)[len(files):]: ax.axis('off')
fig.suptitle('Microduck (Feetech HD-1910) — placas para Creality K1 Max (mesa 300×300 mm)', fontsize=13)
plt.tight_layout(); plt.savefig(sys.argv[2], dpi=110)
