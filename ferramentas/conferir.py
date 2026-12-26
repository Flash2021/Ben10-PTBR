import UnityPy,csv,io,re,sys
env=UnityPy.load('saida/resources.assets')
t=[o.read() for o in env.objects if o.type.name=='TextAsset' and o.read().m_Name=='Common'][0].m_Script
rows=list(csv.reader(io.StringIO(t,newline='')))
orig=list(csv.reader(open('analise/Common.txt',encoding='utf-8',newline='')))
assert len(rows)==len(orig) and all(len(r)==8 for r in rows)
tok=lambda s:sorted(re.findall(r'&[^;&]+;|\{\d\}',s))
prob=0
for a,b in zip(orig[1:],rows[1:]):
    assert a[0]==b[0] and a[3:]==b[3:]
    for i in (1,2):
        if tok(a[i])!=tok(b[i]): print('TOKEN',a[0],i,tok(a[i]),tok(b[i])); prob+=1
        if a[i].count('\n')!=b[i].count('\n'): print('QUEBRA',a[0],i); prob+=1
        if re.search(r'\b(tu|te|ti|contigo|vós)\b',b[i],re.I) and 0: pass
print('linhas',len(rows)-1,'problemas',prob)
# letras fora da fonte Ahkio (Latin-1)
fora=set(c for r in rows[1:] for c in r[1]+r[2] if ord(c)>255 and c not in '…’‘“”—–™®')
print('caracteres fora do Latin-1:',fora)
