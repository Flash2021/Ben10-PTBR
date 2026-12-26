import UnityPy,os
D=r"C:/Program Files (x86)/Steam/steamapps/common/Ben 10/Ben10_Data"
n=0
for f in ['sharedassets0.assets','sharedassets1.assets','sharedassets2.assets','resources.assets','sharedassets3.assets','sharedassets4.assets']:
    env=UnityPy.load(os.path.join(D,f))
    for o in env.objects:
        if o.type.name=='Texture2D':
            try:
                d=o.read()
                if d.m_Width<64 or d.m_Height<32: continue
                if d.m_Name.startswith('LDR_LLL'): continue
                d.image.save(f"analise/tex/{f.split('.')[0]}_{o.path_id}_{d.m_Name}.png"); n+=1
            except Exception as e: print('err',f,o.path_id,e)
print(n)
