# Ben 10 — Tradução PT-BR

**Tradução PT-BR: Flash21** · versão 1.0 · para a versão Steam do jogo (Ben 10, 2017)

## Baixar

👉 **[Baixe o instalador na página de Releases](https://github.com/Flash2021/Ben10-PTBR/releases/latest)** (`Ben10_Traducao_PTBR_v1.0.exe`).

1. Feche o jogo.
2. Execute o instalador. Ele encontra o jogo sozinho (ou selecione o `Ben10.exe` na pasta do jogo).
3. Abra o jogo pela Steam.

Se a Steam restaurar os arquivos do jogo, é só executar o instalador de novo. Para remover, desinstale pelo Windows (Configurações > Aplicativos). Mais detalhes no [LEIAME](instalador/LEIAME.txt).

## Sobre a tradução

Tradução completa para português do Brasil, feita a partir do inglês, o idioma original do jogo.

- Menus (principal, pausa, opções, controles, loja de reforços, cartas Sumô), inclusive os nomes dos idiomas
- Legendas de todas as cenas e as falas do Ben, dos aliens, da Gwen, do Vovô Max e dos vilões durante as fases
- Tutoriais, dicas da tela de carregamento e textos das conquistas no jogo
- Placas do cenário: Ferro-Velho do Doce Sam, entrada do parque, cabines de ingressos, placas de rua e caixa do correio

O português ocupa o lugar do **inglês**; as vozes continuam em inglês, com legendas em português. Continuam no original os nomes nos créditos, as teclas na tela de controles e o que a Steam mostra fora do jogo.

![Amostra da tradução no jogo](docs/amostra.jpg)

![Placa do ferro-velho: original e tradução](docs/placa_ferro_velho.jpg)

## Apoie o tradutor

A tradução é **gratuita**. Se ela te ajudou e você quiser apoiar o trabalho (totalmente opcional):

**LivePix: https://livepix.gg/flash21**

<img src="apoio_livepix.png" alt="QR code do LivePix de Flash21" width="220">

## O que tem neste repositório

| Pasta | Conteúdo |
|---|---|
| `traducao/` | `partes/*.tsv` (a tradução, por assunto: `id`, português e, quando o inglês britânico difere, a variante), `pt.tsv` (tudo junto) e `original_en.tsv` (o inglês original) |
| `placas/` | Texturas das placas do cenário: `original_en/` e `pt/` (PNG) |
| `docs/` | Glossário, decisões de tradução e comparações das placas |
| `ferramentas/` | Scripts Python (leitura e gravação do arquivo de textos, medição das caixas, placas, lista de idiomas, conferência) |
| `instalador/` | Script do Inno Setup, LEIAME e imagens do instalador |

Encontrou um erro? Abra uma *issue* dizendo onde aparece e como está.

## Como gerar a tradução a partir do código

Requer Python 3.12 com UnityPy 1.25, TypeTreeGeneratorAPI, Pillow, numpy e opencv-python, e o jogo instalado com os arquivos originais (sem a tradução). Execute na pasta do repositório. Os scripts procuram o jogo na pasta padrão da Steam (`C:/Program Files (x86)/Steam/steamapps/common/Ben 10`); se o seu estiver em outro lugar, ajuste a primeira linha deles.

0. `python ferramentas/copia_originais.py "<pasta do jogo>"` — copia para `backup/` os 5 arquivos originais que a tradução altera, conferindo o SHA-1 guardado em `instalador/hashes.iss`.
1. `mkdir -p texto/placas saida && cat traducao/partes/*.tsv > texto/pt.tsv && cp placas/pt/*.png texto/placas/` — prepara as pastas de trabalho.
   `python ferramentas/dump_common.py` — extrai o texto original para `analise/` (usado pela conferência).
   `python ferramentas/build.py saida/resources.assets` — grava os textos.
2. `python ferramentas/conferir.py saida/resources.assets` — confere linhas, códigos, quebras e letras da fonte.
3. `python ferramentas/inserir_placas.py` — grava as placas de `texto/placas/` nos `sharedassets`; `conferir_placas.py` confere.
4. `python ferramentas/idiomas.py --gravar` — troca a lista de nomes de idiomas em `level3` e `sharedassets1.assets`.
5. `python ferramentas/build_instalador.py` (copia `saida/` para `instalador/arquivos/` e atualiza `instalador/hashes.iss`) e compile `instalador/Ben10_PTBR.iss` no Inno Setup 6.

Para voltar ao original, devolva os arquivos guardados ou use "Verificar integridade dos arquivos" na Steam.

## Aviso

Tradução feita por fã, gratuita e sem vínculo com as empresas detentoras do jogo.
Os direitos do jogo, dos textos originais e das imagens originais pertencem à Cartoon Network, à Torus Games e à Outright Games.
Este repositório não contém o jogo: é preciso ter a versão Steam original.
