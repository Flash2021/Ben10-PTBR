"""Monta resources.assets com o Common traduzido (PT nos dois slots en_GB/en_US).
uso: build.py saida.assets
texto/pt.tsv: id<TAB>pt[<TAB>pt_GB]  (\\n escapado; id repetido no CSV = id#2)"""
import UnityPy,csv,io,sys,os
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
env=UnityPy.load(os.path.join(B,'backup','resources.assets'))
un=lambda s:s.replace('\\n','\r\n')
pt={}
for l in open(os.path.join(B,'texto','pt.tsv'),encoding='utf-8'):
    l=l.rstrip('\n')
    if not l or l.startswith('#'): continue
    c=l.split('\t'); us=un(c[1]); gb=un(c[2]) if len(c)>2 else us
    pt[c[0]]=(gb,us)
for o in env.objects:
    if o.type.name=='TextAsset' and o.read().m_Name=='Common':
        d=o.read(); src=d.m_Script
        rows=list(csv.reader(io.StringIO(src,newline='')))
        vis={}; n=0; falta=[]
        for r in rows[1:]:
            if not r: continue
            vis[r[0]]=vis.get(r[0],0)+1
            k=r[0] if vis[r[0]]==1 else f"{r[0]}#{vis[r[0]]}"
            if k in pt: r[1],r[2]=pt[k]; n+=1
            else: falta.append(k)
        out=io.StringIO(); csv.writer(out,lineterminator='\r\n').writerows(rows)
        new=out.getvalue()
        if not src.endswith('\n'): new=new[:-2]
        d.m_Script=new; d.save()
        print('trocadas',n,'de',len(rows)-1,'faltando',falta[:10])
open(sys.argv[1],'wb').write(env.file.save())
