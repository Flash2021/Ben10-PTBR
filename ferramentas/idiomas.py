"""Troca a lista fixa de nomes de idiomas (British English...) em level3 e sharedassets1.assets, direto nos bytes."""
import UnityPy, sys, os, shutil, struct
D = r"C:/Program Files (x86)/Steam/steamapps/common/Ben 10/Ben10_Data"
VELHO = ['British English', 'American English', 'French', 'French-Canadian', 'Italian', 'German', 'Spanish', 'Mexican Spanish']
NOVO = ['Português', 'Português (EUA)', 'Francês', 'Francês (Canadá)', 'Italiano', 'Alemão', 'Espanhol', 'Espanhol (México)']
def lista(ss):
    b = struct.pack('<i', len(ss))
    for s in ss:
        e = s.encode('utf-8'); b += struct.pack('<i', len(e)) + e + b'\0' * (-len(e) % 4)
    return b
A, N = lista(VELHO), lista(NOVO)
for f in ['level3', 'sharedassets1.assets']:
    src = os.path.join('backup', f)
    if not os.path.exists(src): shutil.copyfile(os.path.join(D, f), src)
    env = UnityPy.load(src)
    fl = list(env.files.values())[0]
    n = 0
    for pid, ob in fl.objects.items():
        r = ob.get_raw_data()
        if A in r:
            k = r.count(A); print(f, pid, ob.type.name, 'ocorrências', k)
            ob.set_raw_data(r.replace(A, N)); n += k
    print(f, 'trocas', n)
    if '--gravar' in sys.argv: open(os.path.join('saida', f), 'wb').write(fl.save())
