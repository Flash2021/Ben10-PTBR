import UnityPy,os
D=r"C:/Program Files (x86)/Steam/steamapps/common/Ben 10/Ben10_Data"
feitos=set(os.listdir('analise/tex'))
n=0
for f in sorted(os.listdir(D)):
    if not (f.startswith('sharedassets') or f.startswith('level')) or f.endswith(('.resS','.resource')): continue
    if f in ('sharedassets0.assets','sharedassets1.assets','sharedassets2.assets'): continue
    env=UnityPy.load(os.path.join(D,f))
    for o in env.objects:
        if o.type.name=='Texture2D':
            try:
                d=o.read()
                if d.m_Width<64 or d.m_Height<64: continue
                nm=d.m_Name
                if any(k in nm.lower() for k in ('_n','normal','lightmap','reflection','_mask','_ao','_e.','noise','_r.')) and not nm.endswith('BC'): pass
                im=d.image; im.thumbnail((512,512))
                im.save(f"analise/tex2/{f.split('.')[0]}_{o.path_id}_{nm[:50]}.png"); n+=1
            except Exception as e: print('err',f,o.path_id,e)
print(n)
