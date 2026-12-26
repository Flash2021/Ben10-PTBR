import UnityPy, sys, os, collections
D=sys.argv[1]
for f in sorted(os.listdir(D)):
    p=os.path.join(D,f)
    if not (f.startswith(('level','sharedassets','resources','globalgame')) and not f.endswith(('.resS','.resource'))): continue
    try: env=UnityPy.load(p)
    except Exception as e: print(f,'ERR',e); continue
    c=collections.Counter(o.type.name for o in env.objects)
    ta=[]
    for o in env.objects:
        if o.type.name=='TextAsset':
            try:
                d=o.read(); ta.append((d.m_Name,len(d.m_Script)))
            except Exception as e: pass
    print(f, dict(c.most_common(8)), ta[:40])
