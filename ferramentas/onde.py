import UnityPy, sys
D=r"C:/Program Files (x86)/Steam/steamapps/common/Ben 10/Ben10_Data/"
lvl, sa, tex = sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3].split(',')]
env=UnityPy.load(D+lvl, D+sa)
fs={k.split('\\')[-1].split('/')[-1]:v for k,v in env.files.items()}
S=fs[sa]; L=fs[lvl]
mats=set()
for pid,o in S.objects.items():
    if o.type.name=='Material':
        m=o.read()
        for k,v in m.m_SavedProperties.m_TexEnvs:
            if v.m_Texture.m_PathID in tex and v.m_Texture.m_FileID==0: mats.add(pid); print('mat',pid,m.m_Name,k)
def pos(t):
    p=[0,0,0]; 
    while t:
        tr=t.read(); p=[p[i]+[tr.m_LocalPosition.x,tr.m_LocalPosition.y,tr.m_LocalPosition.z][i] for i in range(3)]  # aproximado (sem rotação/escala)
        t=tr.m_Father if tr.m_Father.m_PathID else None
    return [round(x,1) for x in p]
for pid,o in L.objects.items():
    if o.type.name=='MeshRenderer':
        r=o.read()
        if any(m.m_PathID in mats and m.m_FileID!=0 for m in r.m_Materials):
            go=r.m_GameObject.read(); print('obj',go.m_Name, pos(go.m_Component[0].component if hasattr(go.m_Component[0],'component') else go.m_Component[0].second))
    if o.type.name=='GameObject':
        g=o.read()
        if 'Player' in g.m_Name and 'Spawn' in g.m_Name or 'Checkpoint' in g.m_Name[:12]:
            c=g.m_Component[0]; print('ref',g.m_Name,pos(c.component if hasattr(c,'component') else c.second))
