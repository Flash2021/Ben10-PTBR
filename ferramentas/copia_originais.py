"""Copia do jogo para backup/ os arquivos originais que a tradução altera, conferindo o hash guardado em instalador/hashes.iss.
Uso: python ferramentas/copia_originais.py "<pasta do jogo>"
Se o arquivo do jogo já estiver traduzido (ou a Steam o tiver mudado), avisa e não copia."""
import os, re, sys, shutil, hashlib
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if len(sys.argv) < 2: sys.exit(__doc__)
J = sys.argv[1]
s = open(os.path.join(P, 'instalador', 'hashes.iss'), encoding='utf-8-sig').read()
campo = lambda n: dict(re.findall(n + r"\[(\d+)\] := '([^']*)';", s))
pac, rel, ho, ht = campo('Pacote'), campo('Rel'), campo('HOrig'), campo('HTrad')
def h(p, n):
    f = hashlib.sha1 if n == 40 else hashlib.sha256
    d = f()
    with open(p, 'rb') as a:
        for b in iter(lambda: a.read(1 << 20), b''): d.update(b)
    return d.hexdigest()
B = os.path.join(P, 'backup'); os.makedirs(B, exist_ok=True); erro = 0
for k in sorted(rel, key=int):
    o = os.path.join(J, rel[k]); n = pac.get(k, os.path.basename(rel[k]))
    if not os.path.exists(o): print('FALTA no jogo:', rel[k]); erro = 1; continue
    x = h(o, len(ho[k]))
    if x == ho[k]: shutil.copyfile(o, os.path.join(B, n)); print('ok', n)
    elif x == ht.get(k): print('JÁ TRADUZIDO no jogo (desinstale a tradução ou verifique os arquivos na Steam):', rel[k]); erro = 1
    else: print('DIFERENTE do original esperado (a Steam atualizou o jogo?):', rel[k]); erro = 1
sys.exit(erro)
