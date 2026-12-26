import UnityPy,os,csv,struct,sys,io
sys.path.insert(0,os.path.dirname(__file__))
from mbraw import mb_info
from UnityPy.helpers.TypeTreeGenerator import TypeTreeGenerator
D=r"C:/Program Files (x86)/Steam/steamapps/common/Ben 10/Ben10_Data"
g=TypeTreeGenerator("5.6.1p2"); g.load_local_dll_folder(D+"/Managed")
e0=UnityPy.load(D+'/sharedassets0.assets'); e0.typetree_generator=g
fa=list(e0.files.values())[0].objects[3839].read_typetree()
pointsize=fa['m_fontInfo']['PointSize']
adv={chr(x['id']):x['xAdvance'] for x in fa['m_glyphInfoList']}
print('pointsize',pointsize)
def largura(s,size):
    return sum(adv.get(c,adv.get('a',0)) for c in s)*size/pointsize
pt={}
for l in open('texto/pt.tsv',encoding='utf-8'):
    c=l.rstrip('\n').split('\t'); pt[c[0].lower()]=c[1:]
orig={x[0].lower():x[2] for x in csv.reader(open('analise/Common.txt',encoding='utf-8',newline='')) if x}
out=open('analise/caixas.tsv','w',encoding='utf-8')
for f in ['sharedassets0.assets','sharedassets1.assets','sharedassets2.assets','level3','level1','level2','level0','resources.assets']:
    env=UnityPy.load(os.path.join(D,f)); env.typetree_generator=g
    objs=list(env.files.values())[0].objects
    for o in env.objects:
        if o.type.name!='MonoBehaviour': continue
        try: t=o.read_typetree()
        except: continue
        if 'm_text' not in t: continue
        key=t['m_text'].strip().lower()
        if key not in pt: continue
        try:
            go=objs[t['m_GameObject']['m_PathID']].read_typetree()
            rt=[objs[c['component']['m_PathID']] for c in go['m_Component'] if objs[c['component']['m_PathID']].type.name=='RectTransform'][0].read_typetree()
            w=rt['m_SizeDelta']['x']; amin=rt['m_AnchorMin']['x']; amax=rt['m_AnchorMax']['x']
        except Exception as e: w=-1;amin=amax=0
        sz=t['m_fontSize']
        for i,s in enumerate(pt[key]):
            for linha in s.split('\\n'):
                lp=largura(linha,sz); lo=max(largura(x,sz) for x in orig[key].split('\n'))
                out.write(f"{f}\t{go.get('m_Name','?')}\t{key}\t{sz}\twrap={t['m_enableWordWrapping']}\tw={w:.0f}\tanc={amin}-{amax}\torig={lo:.0f}\tpt={lp:.0f}\t{linha}\n")
