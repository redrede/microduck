import sys, os, re, json, numpy as np, trimesh, xml.etree.ElementTree as ET
root=sys.argv[1]; out=sys.argv[2]; os.makedirs(out,exist_ok=True)
NS={'m':'http://schemas.microsoft.com/3dmanufacturing/core/2015/02','p':'http://schemas.microsoft.com/3dmanufacturing/production/2015/06'}
P='{http://schemas.microsoft.com/3dmanufacturing/production/2015/06}path'
def T(s):
    v=[float(x) for x in s.split()]; M=np.eye(4); M[:3,:3]=np.array(v[:9]).reshape(3,3).T; M[:3,3]=v[9:12]; return M
cache={}
def load_mesh(path,oid):
    key=(path,oid)
    if key in cache: return cache[key]
    t=ET.parse(os.path.join(root,path.lstrip('/'))).getroot()
    for o in t.find('m:resources',NS).findall('m:object',NS):
        if o.get('id')==oid:
            mesh=o.find('m:mesh',NS)
            V=np.array([[float(v.get(a)) for a in 'xyz'] for v in mesh.find('m:vertices',NS)])
            F=np.array([[int(f.get(a)) for a in ('v1','v2','v3')] for f in mesh.find('m:triangles',NS)])
            cache[key]=(V,F); return V,F
main=ET.parse(os.path.join(root,'3D/3dmodel.model')).getroot()
objs={o.get('id'):o for o in main.find('m:resources',NS).findall('m:object',NS)}
ms=ET.parse(os.path.join(root,'Metadata/model_settings.config')).getroot()
names={}
for o in ms.findall('object'):
    md={m.get('key'):m.get('value') for m in o.findall('metadata')}
    p=o.find('part'); pm={m.get('key'):m.get('value') for m in p.findall('metadata')}
    names[o.get('id')]=md.get('name') if md.get('name')!='1' else pm.get('source_file')
plates={}
for pl in ms.findall('plate'):
    pid=[m.get('value') for m in pl.findall('metadata') if m.get('key')=='plater_id'][0]
    for i in pl.findall('model_instance'):
        plates[i.find("metadata[@key='object_id']").get('value')]=int(pid)
res=[]
for it in main.find('m:build',NS).findall('m:item',NS):
    oid=it.get('objectid'); Mi=T(it.get('transform')) if it.get('transform') else np.eye(4)
    parts=[]
    for c in objs[oid].find('m:components',NS).findall('m:component',NS):
        V,F=load_mesh(c.get(P),c.get('objectid')); Mc=T(c.get('transform')) if c.get('transform') else np.eye(4)
        M=Mi@Mc; Vh=np.c_[V,np.ones(len(V))]@M.T
        parts.append(trimesh.Trimesh(Vh[:,:3],F,process=False))
    m=trimesh.util.concatenate(parts)
    m.apply_translation([-m.bounds[0][0]-(m.extents[0]/2)*0, 0,0])
    nm=names.get(oid,oid); res.append((oid,nm,plates.get(oid),m))
json.dump([[r[0],r[1],r[2],[round(x,1) for x in r[3].extents]] for r in res],open(os.path.join(out,'index.json'),'w'),ensure_ascii=False,indent=0)
for oid,nm,pl,m in res:
    print(pl,oid,nm,[round(x,1) for x in m.extents], 'z0=%.2f'%m.bounds[0][2], 'watertight',m.is_watertight)
import pickle; pickle.dump([(r[0],r[1],r[2],r[3].vertices,r[3].faces) for r in res],open(os.path.join(out,'meshes.pkl'),'wb'))
