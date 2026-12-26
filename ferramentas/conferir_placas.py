import UnityPy, os, numpy as np
from PIL import Image
G = r"C:/Program Files (x86)/Steam/steamapps/common/Ben 10/Ben10_Data"
alvo = {'sharedassets10.assets': {145: 'T_JunkyardSign_01'},
        'sharedassets5.assets': {224: 'T_CarnivalEntrance_BC', 215: 'T_GameBooth_BC', 300: 'T_GameBooth_02_BC', 232: 'T_TrafficLight_BC', 307: 'T_PostBox_BC'}}
for f, ids in alvo.items():
    o = [x for x in UnityPy.load('backup/' + f, G + '/' + f + '.resS').files.values() if hasattr(x, 'objects')][0]
    n = [x for x in UnityPy.load('saida/' + f, G + '/' + f + '.resS').files.values() if hasattr(x, 'objects')][0]
    assert set(o.objects) == set(n.objects)
    dif = [p for p in o.objects if o.objects[p].get_raw_data() != n.objects[p].get_raw_data()]
    print(f, 'objetos', len(o.objects), 'alterados', sorted(dif))
    for p in ids:
        a = np.asarray(n.objects[p].read().image.convert('RGB')).astype(int)
        b = np.asarray(Image.open('texto/placas/' + ids[p] + '.png').convert('RGB')).astype(int)
        print('  ', ids[p], 'erro médio DXT', round(np.abs(a - b).mean(), 2), 'mips', n.objects[p].read().m_MipCount)
    # amostra de textura não alterada ainda lê do .resS
    for p in list(o.objects)[:400]:
        if o.objects[p].type.name == 'Texture2D' and p not in ids:
            x = np.asarray(n.objects[p].read().image); y = np.asarray(o.objects[p].read().image)
            print('   intacta', o.objects[p].read().m_Name, (x == y).all()); break
