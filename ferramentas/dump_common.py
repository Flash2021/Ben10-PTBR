"""Extrai os TextAssets do resources.assets ORIGINAL (backup/) para analise/<nome>.txt (conferir.py usa analise/Common.txt)."""
import UnityPy, os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(P, 'analise'), exist_ok=True)
env = UnityPy.load(os.path.join(P, 'backup', 'resources.assets'))
for o in env.objects:
    if o.type.name == 'TextAsset':
        d = o.read()
        b = d.m_Script.encode('utf-8', 'surrogateescape') if isinstance(d.m_Script, str) else d.m_Script
        open(os.path.join(P, 'analise', d.m_Name + '.txt'), 'wb').write(b)
