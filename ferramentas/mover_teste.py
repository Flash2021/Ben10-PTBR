"""SÓ PARA TESTE: copia level5 do backup traduzido? não: parte do level5 instalado normal (backup = original do jogo, sem mudanças nossas)
e move a entrada do parque e uma cabine para perto do início da fase. Gera teste/level5_teleporte."""
import UnityPy, sys, math
rotY = float(sys.argv[1]) if len(sys.argv) > 1 else 0
env=UnityPy.load('backup/level5'); L=list(env.files.values())[0]
def trof(go):
    c=go.m_Component[0]; c=c.component if hasattr(c,'component') else c[1]; return c.read()
def raiz_util(tr):
    # sobe até o pai cujo pai é a raiz da cena (ou nenhum)
    cad=[tr]
    while tr.m_Father.m_PathID:
        tr=tr.m_Father.read(); cad.append(tr)
    return cad
alvos={'SM_Town_Carnival_Entrance':(0,0,262),'SM_GameBooth 1':(-8,0,256)}
feito=set()
for pid,o in L.objects.items():
    if o.type.name!='GameObject': continue
    g=o.read()
    if g.m_Name in alvos and g.m_Name not in feito:
        cad=raiz_util(trof(g))
        nomes=[t.m_GameObject.read().m_Name for t in cad]; print(g.m_Name,'cadeia',nomes)
        # move o próprio objeto, zerando a herança: coloca local = alvo - posição do pai (sem rotação do pai)
        tr=cad[0]; pp=[0,0,0]
        for t in cad[1:]: pp=[pp[i]+[t.m_LocalPosition.x,t.m_LocalPosition.y,t.m_LocalPosition.z][i] for i in range(3)]
        x,y,z=alvos[g.m_Name]; tr.m_LocalPosition.x=x-pp[0]; tr.m_LocalPosition.y=y-pp[1]; tr.m_LocalPosition.z=z-pp[2]
        a=math.radians(rotY)/2; tr.m_LocalRotation.x=0; tr.m_LocalRotation.y=math.sin(a); tr.m_LocalRotation.z=0; tr.m_LocalRotation.w=math.cos(a)
        tr.save(); feito.add(g.m_Name)
        # filhos (portões) acompanham se forem filhos; se forem irmãos, move também
for pid,o in L.objects.items():
    if o.type.name=='GameObject':
        g=o.read()
        if g.m_Name in('SM_Town_Carnival_Gate_L','SM_Town_Carnival_Gate_R'):
            print(g.m_Name,'pai',[t.m_GameObject.read().m_Name for t in raiz_util(trof(g))])
open('teste/level5_teleporte','wb').write(L.save())
