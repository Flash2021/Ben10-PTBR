"""Copia saida/ para instalador/arquivos/ e gera instalador/hashes.iss (SHA-1 dos originais em backup/ e dos traduzidos)."""
import os, hashlib, shutil
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B, OUT = os.path.join(P, 'backup'), os.path.join(P, 'saida')
I = os.path.join(P, 'instalador'); A = os.path.join(I, 'arquivos'); os.makedirs(A, exist_ok=True)
ARQ = [('resources.assets', r'Ben10_Data\resources.assets'),
       ('sharedassets5.assets', r'Ben10_Data\sharedassets5.assets'),
       ('sharedassets10.assets', r'Ben10_Data\sharedassets10.assets'),
       ('sharedassets1.assets', r'Ben10_Data\sharedassets1.assets'),
       ('level3', r'Ben10_Data\level3')]
sha = lambda p: hashlib.sha1(open(p, 'rb').read()).hexdigest()
linhas = []
for k, (nome, rel) in enumerate(ARQ):
    shutil.copyfile(os.path.join(OUT, nome), os.path.join(A, nome))
    o, t = sha(os.path.join(B, nome)), sha(os.path.join(OUT, nome))
    assert o != t
    linhas += [f"  Pacote[{k}] := '{nome}';", f"  Rel[{k}] := '{rel}';", f"  HOrig[{k}] := '{o}';", f"  HTrad[{k}] := '{t}';"]
open(os.path.join(I, 'hashes.iss'), 'w', encoding='utf-8-sig').write(
    '// gerado por ferramentas\\build_instalador.py\nprocedure CarregaTabela;\nbegin\n' + '\n'.join(linhas) + '\nend;\n')

print('ok', len(ARQ))
