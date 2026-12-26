"""Redesenha em PT as placas do cenário. Lê os PNG originais em analise/placas,
grava em texto/placas/<nome>.png (tamanho cheio, para reinserir com inserir_placas.py)."""
import os, numpy as np, cv2, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(B, 'analise', 'placas'); OUT = os.path.join(B, 'texto', 'placas'); os.makedirs(OUT, exist_ok=True)
FT = lambda n, s, w=None: _ft(n, s, w)
def _ft(n, s, w):
    f = ImageFont.truetype(os.path.join(B, 'fontes', n), s)
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f
rng = np.random.default_rng(2121)

def apagar(im, box, cond, dil=4, raio=7):
    """inpaint dos pixels de texto (cond sobre array RGB int) dentro de box"""
    a = np.asarray(im.convert('RGB')).copy()
    x0, y0, x1, y1 = box
    sub = a[y0:y1, x0:x1].astype(int)
    m = np.zeros(a.shape[:2], np.uint8)
    m[y0:y1, x0:x1] = cond(sub).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((dil * 2 + 1, dil * 2 + 1), np.uint8))
    r = cv2.inpaint(a, m, raio, cv2.INPAINT_TELEA)
    # devolve o grão: ruído com o desvio do fundo vizinho
    viz = a[y0:y1, x0:x1][m[y0:y1, x0:x1] == 0].astype(float)
    sd = viz.std(0).mean() * 0.6 if len(viz) else 0
    nz = rng.normal(0, sd, a.shape[:2])[..., None]
    nz = cv2.GaussianBlur(nz.astype(np.float32), (0, 0), 1.2)[..., None] * 1.6
    rr = r.astype(float); mm = (m > 0)[..., None]
    rr = np.where(mm, np.clip(rr + nz, 0, 255), rr)
    return Image.fromarray(rr.astype(np.uint8)), m

def mascara_texto(size, linhas):
    """linhas: (texto, fonte, (cx, cy), escala_x, inclinação, rotação); devolve L"""
    M = Image.new('L', size, 0)
    for item in linhas:
        t, f, (cx, cy), sx, shear, rot = item[:6]; tr = item[6] if len(item) > 6 else 0
        bb = f.getbbox(t); w, h = bb[2] - bb[0] + tr * len(t), bb[3] - bb[1]
        pad = 40
        L = Image.new('L', (w + pad * 2, h + pad * 2), 0)
        if tr:
            x = pad - bb[0]; dr = ImageDraw.Draw(L)
            for ch in t:
                dr.text((x, pad - bb[1]), ch, fill=255, font=f); x += f.getlength(ch) + tr
        else:
            ImageDraw.Draw(L).text((pad - bb[0], pad - bb[1]), t, fill=255, font=f)
        if sx != 1: L = L.resize((int(L.width * sx), L.height), Image.LANCZOS)
        if shear: L = L.transform(L.size, Image.AFFINE, (1, shear, -shear * L.height / 2, 0, 1, 0), Image.BICUBIC)
        if rot: L = L.rotate(rot, Image.BICUBIC, expand=True)
        M.paste(ImageChops.lighter(M.crop((int(cx - L.width / 2), int(cy - L.height / 2), int(cx - L.width / 2) + L.width, int(cy - L.height / 2) + L.height)), L),
                (int(cx - L.width / 2), int(cy - L.height / 2)))
    return M

def pintar(im, M, cor, grao=None, blur=0.6):
    M = M.filter(ImageFilter.GaussianBlur(blur))
    a = np.asarray(M).astype(float) / 255
    if grao is not None: a = a * grao
    base = np.asarray(im.convert('RGB')).astype(float)
    c = np.array(cor, float)
    if c.ndim == 1: c = c[None, None, :]
    out = base * (1 - a[..., None]) + c * a[..., None]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

def grao_manchas(shape, dens=0.25, esc=2.0, minimo=0.55):
    """falhas claras tipo tinta gasta (ferro-velho)"""
    n = rng.random(shape).astype(np.float32)
    n = cv2.GaussianBlur(n, (0, 0), esc)
    n = (n - n.min()) / (n.max() - n.min())
    return np.clip(minimo + (1 - minimo) * (n > dens) + 0.25 * n, 0, 1)

def grao_giz(shape):
    """traços de giz/pincel seco quase horizontais (placas de rua)"""
    n = rng.random(shape).astype(np.float32)
    k = np.zeros((1, 25), np.float32); k[:] = 1 / 25
    n = cv2.filter2D(n, -1, k)
    n = (n - n.min()) / (n.max() - n.min())
    return np.clip((n - 0.30) * 2.2, 0.15, 1)

def cor_media(im, box, cond):
    a = np.asarray(im.convert('RGB')).astype(int)[box[1]:box[3], box[0]:box[2]]
    m = cond(a); return tuple(a[m].mean(0).astype(int))

def salvar(im, nome): im.save(os.path.join(OUT, nome + '.png')); print('ok', nome)

# ---------- 1. Ferro-velho (sharedassets10 #145) ----------
f = 'sharedassets10_145_T_JunkyardSign_01.png'
im = Image.open(os.path.join(SRC, f)).convert('RGB')
verm = lambda s: (s[..., 0] - s[..., 2] > 45) & (s[..., 0] < 210)
cor = (126, 32, 26)
def grao_tinta(sh):  # tinta gasta: flocos claros pequenos e densos
    n = rng.random(sh).astype(np.float32); n = cv2.GaussianBlur(n, (0, 0), 1.1)
    n = (n - n.mean()) / n.std()
    g = np.clip(1 - 0.55 * (n > 0.9) - 0.25 * (n > 0.4), 0.3, 1)
    return cv2.GaussianBlur(g.astype(np.float32), (0, 0), 0.6)
im2, _ = apagar(im, (360, 1300, 1660, 1745), verm, dil=3)
W, H = im.size
linhas = [('FERRO-VELHO', FT('LibreCaslon.ttf', 188, 700), (1008, 1393), 0.74, 0, 0)]
im2 = pintar(im2, mascara_texto((W, H), linhas).filter(ImageFilter.MaxFilter(5)), cor, grao_tinta((H, W)))
linhas = [('DO DOCE SAM', FT('OldStandard.ttf', 98, 500), (1020, 1538), 1.12, 0, 0, 26)]
im2 = pintar(im2, mascara_texto((W, H), linhas), cor, grao_tinta((H, W)))
lf = FT('font_LilitaOne-Regular.ttf', 58)
linhas = [('Porque aqui zum-ca', lf, (1045, 1645), 0.95, -0.30, -2, 6), ('se joga nada fora!', lf, (1105, 1707), 0.95, -0.30, -2, 6)]
im2 = pintar(im2, mascara_texto((W, H), linhas), cor, grao_tinta((H, W)))
salvar(im2, 'T_JunkyardSign_01')

# ---------- 2. CARNIVAL -> PARQUE (sharedassets5 #224) ----------
f = 'sharedassets5_224_T_CarnivalEntrance_BC.png'
im = Image.open(os.path.join(SRC, f)).convert('RGB')
a = np.asarray(im).astype(int)
x0, y0, x1, y1 = 200, 560, 1080, 760
sub = a[y0:y1, x0:x1]
rosa_m = (sub[..., 0] > 140) & (sub[..., 1] < 70) & (sub[..., 2] > 30)
rosa_bg = rosa_m & (np.abs(sub - np.array([189, 2, 57])).sum(2) < 55)
n, lab, st, _ = cv2.connectedComponentsWithStats(rosa_m.astype(np.uint8))
k = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); comp = (lab == k).astype(np.uint8)
hull = cv2.convexHull(cv2.findNonZero(comp))
faixa = np.zeros(comp.shape, np.uint8); cv2.fillPoly(faixa, [hull], 1)
faixa = cv2.erode(faixa, np.ones((5, 5), np.uint8))
letra = (faixa > 0) & ~rosa_bg
letra = cv2.dilate(letra.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & (faixa > 0)
amostras = sub[rosa_bg & ~letra]
novo_sub = sub.copy()
idx = rng.integers(0, len(amostras), letra.sum())
novo_sub[letra] = amostras[idx]
liso = cv2.medianBlur(novo_sub.astype(np.uint8), 5).astype(int)
novo_sub[letra] = (liso[letra] * 0.6 + novo_sub[letra] * 0.4).astype(int)
a2 = a.copy(); a2[y0:y1, x0:x1] = novo_sub
im2 = Image.fromarray(a2.astype(np.uint8))
W, H = im.size
rf = FT('Rye-Regular.ttf', 112)
txt = [('PARQUE', rf, (640, 662), 1.0, 0, 1.2, 40)]
M = mascara_texto((W, H), txt)
fora = M.filter(ImageFilter.MaxFilter(7))
dentro = M.filter(ImageFilter.MinFilter(5))
im2 = pintar(im2, fora, (20, 3, 8), blur=0.6)
im2 = pintar(im2, dentro, (214, 52, 104), grao_manchas((H, W), minimo=0.85), blur=0.5)
salvar(im2, 'T_CarnivalEntrance_BC')

# ---------- 3. TICKETS -> INGRESSOS (sharedassets5 #215 e #300) ----------
for pid, nome in ((215, 'T_GameBooth_BC'), (300, 'T_GameBooth_02_BC')):
    im = Image.open(os.path.join(SRC, f'sharedassets5_{pid}_{nome}.png')).convert('RGB')
    box = (1808, 350, 1924, 725)
    branco = lambda s: (s.sum(2) > 540)
    cor = cor_media(im, box, lambda s: s.sum(2) > 650)
    im2, _ = apagar(im, box, branco, dil=5)
    W, H = im.size
    nf = FT('Neucha.ttf', 74)
    M = mascara_texto((W, H), [('INGRESSOS', nf, (1856, 540), 0.92, 0, 90)])
    im2 = pintar(im2, M.filter(ImageFilter.MaxFilter(5)), cor, grao_manchas((H, W), minimo=0.75), blur=0.8)
    salvar(im2, nome)

# ---------- 4. Placas de rua (sharedassets5 #232) ----------
f = 'sharedassets5_232_T_TrafficLight_BC.png'
im = Image.open(os.path.join(SRC, f)).convert('RGB')
giz = lambda s: (s[..., 1] - 113 > 28) & (s[..., 0] > 85)
cor = (128, 176, 136)
W, H = im.size
nf = FT('Neucha.ttf', 84)
nf2 = FT('Neucha.ttf', 76)
for box, txt, c, fonte, sx, flip in [((1585, 1015, 1850, 1130), 'RUA 3', (1710, 1068), nf, 1.0, True),
                                      ((1590, 1260, 1830, 1355), 'RUA 3', (1710, 1308), nf, 1.0, False),
                                      ((1540, 1570, 1880, 1650), 'R. CENTRAL', (1712, 1608), nf2, 0.80, True),
                                      ((1540, 1800, 1880, 1880), 'R. CENTRAL', (1700, 1840), nf2, 0.80, False)]:
    im, _ = apagar(im, box, giz, dil=6)
    M = mascara_texto((W, H), [(txt, fonte, c, sx, 0, 0, 7)])
    if flip:  # verso espelhado: espelha só a área da placa
        x0, y0, x1, y1 = box
        reg = M.crop(box).transpose(Image.FLIP_LEFT_RIGHT); M = Image.new('L', (W, H), 0); M.paste(reg, (x0, y0))
    im = pintar(im, M.filter(ImageFilter.MaxFilter(5)), cor, np.clip(grao_giz((H, W)) * 1.5, 0, 1), blur=0.9)
salvar(im, 'T_TrafficLight_BC')

# ---------- 5. POST -> CORREIO (sharedassets5 #307) ----------
f = 'sharedassets5_307_T_PostBox_BC.png'
im = Image.open(os.path.join(SRC, f)).convert('RGB')
box = (125, 1645, 425, 1770)
cor = cor_media(im, box, lambda s: s.sum(2) > 620)
im2, _ = apagar(im, box, lambda s: s.sum(2) > 520, dil=3)
W, H = im.size
M = mascara_texto((W, H), [('CORREIO', FT('Neucha.ttf', 112), (275, 1707), 0.78, 0, 0, 8)])
im2 = pintar(im2, M.filter(ImageFilter.MaxFilter(5)), cor, None, blur=0.7)
salvar(im2, 'T_PostBox_BC')
