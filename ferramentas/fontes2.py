import UnityPy,os
D=r"C:/Program Files (x86)/Steam/steamapps/common/Ben 10/Ben10_Data"
for f in sorted(os.listdir(D)):
    if f.endswith(('.resS','.resource','.txt','.bmp','.info')) or os.path.isdir(os.path.join(D,f)): continue
    env=UnityPy.load(os.path.join(D,f))
    for o in env.objects:
        if o.type.name in ('Font',):
            d=o.read(); print(f,o.path_id,'Font',d.m_Name)
        elif o.type.name=='MonoBehaviour':
            try:
                d=o.read(); 
                sc=d.m_Script.read().m_ClassName if d.m_Script else ''
            except Exception as e: continue
            if 'Font' in sc: print(f,o.path_id,sc,d.m_Name)
