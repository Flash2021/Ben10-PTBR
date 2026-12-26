import UnityPy, sys, collections
D=r"C:/Program Files (x86)/Steam/steamapps/common/Ben 10/Ben10_Data/"
lvl=sys.argv[1]; alvo=set(sys.argv[2].split(','))
import os
env=UnityPy.load(D+lvl,*[D+f for f in os.listdir(D) if f.startswith('sharedassets') and f.endswith('.assets')])
L=[v for k,v in env.files.items() if k.replace('\\','/').endswith('/'+lvl)][0]
def pos(tr):
    p=[0,0,0]
    while True:
        p=[p[0]+tr.m_LocalPosition.x,p[1]+tr.m_LocalPosition.y,p[2]+tr.m_LocalPosition.z]
        if not tr.m_Father.m_PathID: break
        tr=tr.m_Father.read()
    return [round(x) for x in p]
cnt=collections.Counter()
for pid,o in L.objects.items():
    if o.type.name in('MeshRenderer','SkinnedMeshRenderer'):
        r=o.read()
        for m in r.m_Materials:
            try: n=m.read().m_Name
            except Exception: continue
            if n in alvo:
                go=r.m_GameObject.read(); c=go.m_Component[0]; c=c.component if hasattr(c,'component') else c[1]
                print(n, go.m_Name, pos(c.read()))
    if o.type.name=='GameObject':
        g=o.read()
        if g.m_Name=='StartTransform':
            c=g.m_Component[0]; c=c.component if hasattr(c,'component') else c[1]; print('START',pos(c.read()))
