import UnityPy
env=UnityPy.load(r"C:/Program Files (x86)/Steam/steamapps/common/Ben 10/Ben10_Data/resources.assets")
for o in env.objects:
    if o.type.name=='TextAsset':
        d=o.read()
        b=d.m_Script.encode('utf-8','surrogateescape') if isinstance(d.m_Script,str) else d.m_Script
        open('analise/'+d.m_Name+'.txt','wb').write(b)
