import trimesh, numpy as np, os, sys
D='microduck_K1Max/STL_pecas_individuais/'
def ev(m):
    m=m.copy(); m.apply_translation([0,0,-m.bounds[0][2]])
    n=m.face_normals; a=m.area_faces; c=m.triangles_center[:,2]
    over=a[(n[:,2]<-0.7071)&(c>=0.3)].sum()
    s=m.section(plane_origin=[0,0,0.15],plane_normal=[0,0,1])
    fl=0
    if s is not None:
        try: fl=s.to_2D()[0].area
        except: pass
    return fl, over, m.extents[2]
for name in sys.argv[1:]:
    m=trimesh.load(D+name+'.stl')
    T,p=m.compute_stable_poses(n_samples=1)
    res=[]
    for i,t in enumerate(T[:12]):
        mm=m.copy(); mm.apply_transform(t); fl,ov,h=ev(mm); res.append((i,round(fl),round(ov),round(h,1),round(p[i],2)))
    cur=ev(m)
    print(name,'ATUAL 1a camada %d, balanco %d, altura %.1f'%cur)
    for r in sorted(res,key=lambda r:(r[2]-2*r[1]))[:4]: print('   pose',r)
