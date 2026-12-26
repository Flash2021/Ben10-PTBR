"""Grava as placas de texto/placas nos .assets (a partir do backup) -> saida/"""
import UnityPy, os
from PIL import Image
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = r"C:/Program Files (x86)/Steam/steamapps/common/Ben 10/Ben10_Data"
alvo = {'sharedassets10.assets': {145: 'T_JunkyardSign_01'},
        'sharedassets5.assets': {224: 'T_CarnivalEntrance_BC', 215: 'T_GameBooth_BC', 300: 'T_GameBooth_02_BC',
                                 232: 'T_TrafficLight_BC', 307: 'T_PostBox_BC'}}
for f, ids in alvo.items():
    # carrega o backup, mas com o .resS do jogo ao lado (mesmo nome)
    env = UnityPy.load(os.path.join(G, f)) if not os.path.exists(os.path.join(B, 'backup', f)) else None
    env = UnityPy.load(os.path.join(B, 'backup', f), os.path.join(G, f + '.resS'))
    fl = [x for x in env.files.values() if hasattr(x, 'objects')][0]
    for pid, nome in ids.items():
        d = fl.objects[pid].read()
        assert d.m_Name == nome, (d.m_Name, nome)
        img = Image.open(os.path.join(B, 'texto', 'placas', nome + '.png')).convert('RGBA')
        d.set_image(img, target_format=d.m_TextureFormat, mipmap_count=d.m_MipCount)
        d.save(); print(f, pid, nome, 'ok')
    open(os.path.join(B, 'saida', f), 'wb').write(fl.save())
