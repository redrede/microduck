import trimesh, glob, os, numpy as np
from trimesh.transformations import rotation_matrix as R
def stats(m):
    m=m.copy(); m.apply_translation([0,0,-m.bounds[0][2]])
    n=m.face_normals; a=m.area_faces; c=m.triangles_center[:,2]
    base=a[(n[:,2]<-0.99)&(c<0.05)].sum()
    over=a[(n[:,2]<-0.7071)&(c>=0.05)].sum()   # >45 deg overhangs off the bed
    return base, over, m.extents[2]
rots={'atual':np.eye(4),'X+90':R(np.pi/2,[1,0,0]),'X-90':R(-np.pi/2,[1,0,0]),'X180':R(np.pi,[1,0,0]),'Y+90':R(np.pi/2,[0,1,0]),'Y-90':R(-np.pi/2,[0,1,0])}
rows=[]
for f in sorted(glob.glob('microduck_K1Max/STL_pecas_individuais/*.stl')):
    m=trimesh.load(f); res={}
    for k,T in rots.items():
        mm=m.copy(); mm.apply_transform(T); res[k]=stats(mm)
    b0,o0,h0=res['atual']
    best=min(res.items(), key=lambda kv:(kv[1][1]-0.5*kv[1][0]))
    flag = '' if best[0]=='atual' or (best[1][1] > o0*0.6 or o0-best[1][1] < 150) else '<-- talvez melhor: '+best[0]
    rows.append((os.path.basename(f), round(b0), round(o0), round(h0,1), best[0], round(best[1][0]), round(best[1][1]), round(best[1][2],1), flag))
print('peca | base mm2 | balanco mm2 | altura | melhor alt | base | balanco | altura')
for r in rows: print(*r, sep=' | ')
