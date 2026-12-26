import UnityPy,os
D=r"C:/Program Files (x86)/Steam/steamapps/common/Ben 10/Ben10_Data"
alvo={'sharedassets10.assets':[145],'sharedassets5.assets':[224,215,300,232,307,172,254,219],'sharedassets12.assets':[39],'sharedassets7.assets':[58,90,93]}
for f,ids in alvo.items():
    env=UnityPy.load(os.path.join(D,f)); objs=list(env.files.values())[0].objects
    for i in ids:
        d=objs[i].read(); print(f,i,d.m_Name,d.m_Width,d.m_Height,d.m_TextureFormat)
        d.image.save(f"analise/placas/{f.split('.')[0]}_{i}_{d.m_Name}.png")
