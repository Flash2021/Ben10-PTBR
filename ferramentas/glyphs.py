import UnityPy,os,sys,struct
sys.path.insert(0,os.path.dirname(__file__))
from mbraw import mb_info
env=UnityPy.load(r"C:/Program Files (x86)/Steam/steamapps/common/Ben 10/Ben10_Data/sharedassets0.assets")
f=list(env.files.values())[0]
for pid in (3839,3998):
    cls,name,r=mb_info(f.objects[pid])
    # procurar lista: count, depois registros de 36 bytes começando por id
    for off in range(0,len(r)-40,4):
        n=struct.unpack_from('<i',r,off)[0]
        if 20<n<2000 and off+4+n*36<=len(r):
            ids=[struct.unpack_from('<i',r,off+4+i*36)[0] for i in range(n)]
            if all(0<i<70000 for i in ids) and ids==sorted(ids) and len(set(ids))==n:
                s=''.join(chr(i) for i in ids)
                print(name,'off',off,'n',n); print(s)
                need='áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÜÇºª'
                print('faltam:',''.join(c for c in need if c not in s)); break
