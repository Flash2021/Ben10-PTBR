import UnityPy,os,sys,collections
from UnityPy.helpers.TypeTreeGenerator import TypeTreeGenerator
D=r"C:/Program Files (x86)/Steam/steamapps/common/Ben 10/Ben10_Data"
g=TypeTreeGenerator("5.6.1p2"); g.load_local_dll_folder(D+"/Managed")
out=open('analise/textos_fixos.tsv','w',encoding='utf-8')
cnt=collections.Counter()
for f in sorted(os.listdir(D)):
    if f.endswith(('.resS','.resource','.txt','.bmp','.info')) or os.path.isdir(os.path.join(D,f)): continue
    env=UnityPy.load(os.path.join(D,f)); env.typetree_generator=g
    for o in env.objects:
        if o.type.name!='MonoBehaviour': continue
        try: t=o.read_typetree()
        except Exception as e: cnt['err']+=1; continue
        for k in ('m_text','m_Text','text','localisationID','m_localisationID','stringID','ID'):
            v=t.get(k)
            if isinstance(v,str) and v.strip():
                out.write(f"{f}\t{o.path_id}\t{k}\t{v!r}\n"); cnt[k]+=1
        for k,v in t.items():
            if isinstance(v,str) and v.strip() and ('ocal' in k or 'ID' in k or 'Key' in k) and k not in ('m_Name',):
                out.write(f"{f}\t{o.path_id}\t{k}\t{v!r}\n"); cnt['loc:'+k]+=1
    print(f,dict(cnt),flush=True)
