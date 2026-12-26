import UnityPy,os,sys
sys.path.insert(0,os.path.dirname(__file__))
from mbraw import mb_info
D=r"C:/Program Files (x86)/Steam/steamapps/common/Ben 10/Ben10_Data"
env=UnityPy.load(D)
for fn,f in env.files.items():
    if not hasattr(f,'objects'): continue
    for pid,o in f.objects.items():
        if o.type.name=='MonoBehaviour':
            try: cls,name,r=mb_info(o)
            except Exception as e: continue
            if 'Font' in cls or 'SDF' in name: print(os.path.basename(fn),pid,cls,name,len(r))
        elif o.type.name in('Font',):
            print(os.path.basename(fn),pid,'Font',o.read().m_Name)
