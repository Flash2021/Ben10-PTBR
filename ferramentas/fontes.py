import UnityPy,os
D=r"C:/Program Files (x86)/Steam/steamapps/common/Ben 10/Ben10_Data"
need='áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÜÇ'
for f in ['resources.assets','sharedassets0.assets','sharedassets1.assets','sharedassets2.assets','level3']:
    env=UnityPy.load(os.path.join(D,f))
    for o in env.objects:
        if o.type.name=='Font':
            d=o.read(); print(f,'Font',d.m_Name, len(d.m_FontData) if hasattr(d,'m_FontData') and d.m_FontData else 0)
        elif o.type.name=='MonoBehaviour':
            try: t=o.read_typetree()
            except Exception: continue
            if 'm_glyphInfoList' in t:
                ch=set(chr(g['id']) for g in t['m_glyphInfoList'])
                miss=''.join(c for c in need if c not in ch)
                print(f,'TMP',t['m_Name'],len(ch),'faltam:',miss)
