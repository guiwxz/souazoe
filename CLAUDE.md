# Zoe | Causas Animais

Produção de conteúdo (Reels, carrosséis, Stories) para o lançamento do perfil **Zoe | Causas Animais** no Instagram e no TikTok (Passo Fundo/RS).

A Zoe é uma cachorra que ficou **6 dias desaparecida** e foi encontrada em **24/09/2026, às 16h, perto do Instituto Menino Deus**, depois de uma grande mobilização da cidade. Os tutores são **Isabela** e **Guilherme**. A estratégia digital é de **Gabriela Fabian**.

A tese da marca: _"A Zoe não será a cachorra que viralizou porque sumiu. Ela será a cachorra que voltou porque uma comunidade se mobilizou, e que agora mobiliza essa comunidade por outros animais."_

## Documentos de referência (ler antes de criar conteúdo)

- `Estrategia_Lancamento_Zoe_Causas_Animais.pdf`: a estratégia completa (posicionamento, bio, os 3 conteúdos de lançamento, a linha editorial da semana 1, os pilares, os Stories de transferência, o que NÃO fazer e as métricas).
- `Carrossel_Apresentacao_Zoe.pdf`: o roteiro card a card do carrossel de apresentação (primeiro post), com a direção de copy e design.

Para ler: `pdftotext -layout <arquivo>.pdf -`

## Resumo da estratégia

**Posicionamento.** A Zoe é a personagem que cria vínculo, a experiência vivida gera utilidade e as causas animais dão o propósito. O perfil não é um perfil genérico de pet nem uma página pesada de sofrimento animal. Três eixos: HISTÓRIA (6 dias, mobilização, reencontro), PERSONALIDADE (rotina, humor, família, recuperação) e PROPÓSITO (desaparecidos, adoção, identificação, prevenção).

**Identidade.** O nome de exibição é "Zoe | Causas Animais", com o mesmo @ nas duas redes: **@souazoe.pf**. Evitar "SOS", "procura-se" e "desaparecida".
Bio: `Fiquei 6 dias perdida. Uma cidade inteira ajudou a me trazer pra casa. ❤️ / Agora minha história vai ajudar outros animais. 🐾 / 📍 Passo Fundo/RS`

**Lançamento.** Não anunciar um perfil vazio: publicar 3 conteúdos antes do chamado público.

1. **Como encontramos a Zoe**: Collab com a Isabela, é o principal conteúdo de transferência de audiência. A veterinária a reconhece saindo do mato perto do Instituto Menino Deus, avisa a família, a equipe procura, uma câmera mostra uma fração de segundo, a Isabela chama e a Zoe aparece.
2. **O que aconteceu nesses 6 dias?**: "a gente não sabe". NUNCA inventar o período desconhecido. Mostrar só o que se sabe (chuva, distância, estado físico, minutos reconstruídos pelas câmeras).
3. **O golpe durante a busca**: utilidade pública (pedido de dinheiro para gasolina, depois para um suposto problema no carro). CTA: "Salva esse vídeo."

**Semana 1:** (1) Como encontramos a Zoe · (2) Onde ela esteve nos 6 dias · (3) O golpe · (4) Como as câmeras reconstruíram os primeiros minutos · (5) 5 coisas que faríamos diferente · (6) Como está a Zoe agora · (7) Manifesto da causa.

**Pilares depois do lançamento:** 40% ZOE (rotina, humor), 25% CAUSA (adoção, ONGs, campanhas verificadas), 25% UTILIDADE (busca, cartazes, câmeras, golpes, prevenção), 10% ARQUIVO (bastidores dos 6 dias).

**Collab:** usar SÓ no lançamento e em grandes campanhas. Rotina e humor saem apenas no perfil da Zoe.

**Papéis das redes:** o Instagram é para comunidade local, Collabs e Stories. O TikTok é para uma narrativa mais crua, com a Isabela falando para a câmera, e títulos pesquisáveis ("cachorro desaparecido: o que fazer").

**O que NÃO fazer:** publicidade ou monetização cedo, pedidos de ajuda sem checagem, inventar fatos, deixar o perfil preso ao desaparecimento, impulsionar antes de entender o que converte.

**Métricas:** views/alcance, visitas ao perfil, seguidores por conteúdo, compartilhamentos, salvamentos, retenção e DMs.

## Direção de copy e visual

- **Voz** (no carrossel): a própria Zoe narra. O humor vem da lógica dela, sem diminuir a gravidade. A família aparece pelos olhos dela.
- **Fotos reais primeiro.** Na fase da busca, usar material documental verdadeiro. No fechamento, uma Zoe segura e em casa (nada de estética de "cachorra perdida").
- Pouco texto na arte, hierarquia forte, frases curtas e respiro.
- Cada assunto (Instituto Menino Deus, golpe, câmeras, estado clínico, quilometragem) tem seu próprio conteúdo. Não antecipar tudo num único post.
- Idioma: português do Brasil.

## Estrutura do projeto

```
drive/        # espelho do Google Drive (NÃO versionado): fonte da verdade da mídia bruta
  dia do encontro/        # vídeos/fotos do reencontro (24/09) + Reel 01 já exportado
  set26/                  # fotos/vídeos de setembro (HEIC/MOV do iPhone)
    cartazes/             # vídeos/fotos da retirada dos cartazes (26/09)
    divulgacao/           # prints dos posts de divulgação durante a busca (Screenshot_AAAAMMDD_HHMMSS = hora do print)
  instagram/apresentação / # material para o carrossel de apresentação (a pasta tem um espaço no final do nome)
  posts/                  # o que já foi publicado (Reel 01 v2, capa, carrossel1 com 9 cards)
  Meme/                   # imagens avulsas
  Zoe archives/           # BANCO de fotos e vídeos ATUAIS da Zoe (a equipe vai enchendo): usar daqui antes de repetir fotos já publicadas
videos/, audios/  # cópias locais de trabalho usadas na geração (NÃO versionadas)
editor/       # pipeline dos Reels em ffmpeg
  build_01.py   # monta o Reel 01 "Como encontramos a Zoe" (1080x1920, 30fps) → saida/video/video1/
  words-01.json # timestamps por palavra (faster-whisper) da narração audios/1.ogg
  build_01_v2.py # Reel 01 v2 "Como encontraram a Zoe?" (~62 s, história em texto na tela + áudio real, sem narração): a versão PUBLICADA do Reel 01
                # (idêntica à de drive/posts/) → saida/video/video1/ (com e sem trilha; só a com trilha é versionada). Lê de videos/
  build_02.py   # monta o Reel 02 "Tchau, cartaz" (retirada dos cartazes, 19,5 s, sem narração) → saida/video/video2/
  trilha_02.py  # trilha original do Reel 02 (120 BPM, sintetizada com numpy+scipy) → audios/trilha-02.wav
  capa_02.py    # capa do Reel 02 (Pillow, padrão da capa do Reel 01, telefones do cartaz borrados) → saida/video/video2/capa-02.png
  build_03.py   # monta o Reel 03 "Os 6 dias da Zoe · Parte 1" (dias 1 e 2, narração da Isabela em audios/1..8.ogg, ~68 s) → saida/video/video3/. Venv Python 3.9 com numpy+scipy+Pillow (`py -3.9 -m venv`); ver a docstring
  words-03.json # timestamps por palavra (faster-whisper medium) da narração do Reel 03, já na linha do tempo final
  trilha_03.py  # trilha original do Reel 03 (75 BPM, piano abafado + pad; zera no bloco do silêncio), chamada pelo build_03
  capa_03.py    # capa do Reel 03 (Pillow, padrão das capas 01/02 + contador de 6 dias e "OS 6 DIAS DA ZOE · PARTE N" para a série) → saida/video/video3/capa-03.png
  build_04.py   # monta o Reel 04 "Os 6 dias da Zoe · Parte 2" (dias 3 a 5, narração em audios/dias3e4e5/1..6.ogg, ~64 s): parecidas com "NÃO ERA ELA",
                # golpes com "GERADA POR IA", as duas câmeras de 18/09 em câmera lenta com círculo e zoom, o mapa uma rua adiante → saida/video/video4/. Mesmo venv do build_03
  words-04.json # timestamps por palavra da narração do Reel 04, já na linha do tempo final
  trilha_04.py  # trilha do Reel 04: contida (75 BPM) até o golpe, abre "animadinha" (104 BPM) no vislumbre das câmeras; chamada pelo build_04
  capa_04.py    # capa do Reel 04 (padrão da capa_03, 5 de 6 dias cheios) → saida/video/video4/capa-04.png
  build_05.py   # monta o Reel 05 "Os 6 dias da Zoe · Parte 3" (qua 23 e qui 24/09, narração em audios/dia6/1..9.ogg, ~77 s): "2 km em 7 minutos",
                # a corrida da sexta câmera por câmera (drive/set26/dia 6e7/camera1..9) com o mapa ep3-camadas → saida/video/video5/. Mesmo venv do build_03
  words-05.json # timestamps por palavra da narração do Reel 05, já na linha do tempo final
  trilha_05.py  # trilha do Reel 05: o groove do vislumbre do Ep. 2 em 120 BPM, com uma marca leve em cada passagem dela numa câmera; chamada pelo build_05
  capa_05.py    # capa do Reel 05 (padrão das capas 03/04, 6 de 6 dias cheios): o mapa da rota + a Zoe recortada → saida/video/video5/capa-05.png
  build_06.py   # Reel 06 "2 anos de Zoe" (16/12, Collab): ~44 s, fotos da adoção + vídeos dela em casa (videos/dogos/, da pasta "Family dogos") + texto na voz da Zoe, sem narração
                # ("Eu fui encontrada duas vezes." → adoção → cresci → flash da busca → "Há 2 anos eu ganhei uma família...") → saida/video/video6/
  trilha_06.py  # trilha do Reel 06 (80 BPM, piano + pad; só pad no flash da busca, abre no reencontro) → audios/trilha-06.wav
  build_07.py   # Reel 07 "Minha mãe com medo de pedir paz no ano novo e eu sumir de novo" (31/12, humor): ~7,6 s do videos/IMG_0525.mov
                # (close na Zoe com a Isa e a câmera se afasta) + headline em caixas creme com sombra rosa, no peito dela (fora dos rostos) → saida/video/video7/
  capa_07.py    # capa do Reel 07 (padrão da capa_02): o olhar de lado dela no close + "Minha mãe com medo de pedir paz no ano novo" → saida/video/video7/capa-07.png
  mapa.py       # mapas 1080x1920 com as ruas reais de Passo Fundo (OpenStreetMap, cache em videos/osm-passo-fundo.json) na identidade da Zoe, via Chrome headless (ex.: python editor/mapa.py ep1; ep2 e ep2-camadas para o Reel 04; ep3 e ep3-camadas para o Reel 05)
  fonts/        # Poppins + Caveat
carrossel/    # template padronizado dos carrosséis (versionado)
  index.html    # 9 cards de 1080x1350, com a identidade visual (o 9º é a chamada para seguir)
  render.sh     # Chrome headless → saida/carrossel/<nome>/zoe-XX.png + _preview.jpg (ex.: ./render.sh carrossel2; padrão carrossel1); usa <nome>.html se existir, senão o index.html
  carrossel2.html # carrossel 2 "Antes de eu sumir, eu fui encontrada" (a adoção, 16/12/2024), 9 cards no padrão do index.html
  fotos_carrossel2.py # fotos do carrossel 2 (drive/dia da adoção, drive/Luma) → img/carrossel2/
  carrossel4.html # carrossel 4 "Adotou um filhote? O que a gente fez quando eu cheguei" (vacinas, cercadinho, tapetinho, comandos, caixinha, adestramento)
  fotos_carrossel4.py # fotos do carrossel 4 (dia da adoção + Zoe archives) → img/carrossel4/
  carrossel5.html # carrossel 5 "Dezembro Verde" (CAUSA: abandono e maus-tratos, lei, denúncia, responsabilidade; verde só como acento)
  fotos_carrossel5.py # fotos do carrossel 5 (Zoe archives + dia da adoção) → img/carrossel5/
  carrossel6.html # carrossel 6 "Animal não é presente surpresa" (22/12, UTILIDADE): visual de embrulho (rosa, fita lilás, etiqueta "Para/De"), diferente do Dezembro Verde
  fotos_carrossel6.py # quadros dos vídeos da Zoe em casa (videos/dogos/) → img/carrossel6/
  carrossel7.html # carrossel 7 "Calor demais é perigoso pra cães e gatos" (UTILIDADE, hipertermia): 9 cards, amarelo-sol só como acento (tag "Verão"),
                  # temperaturas, sinais, primeiros socorros, quem sofre mais, carro, teste da mão no asfalto, prevenção em casa
  fotos_carrossel7.py # fotos do carrossel 7 (Zoe archives) → img/carrossel7/
  carrossel3.html # carrossel 3 "5 coisas que a gente faria diferente" (utilidade): capa lilás com a Zoe recortada, cards numerados
  img/          # fotos já recortadas para cada card (1.jpg..9.jpg; as do carrossel 2 em img/carrossel2/)
  fonts/        # Poppins + Caveat (manuscrita)
capa/         # template HTML da capa do Reel 01 v2 (1080x1920, texto dentro do recorte 3:4 do grid); os Reels 02+ usam editor/capa_0N.py
  index.html    # foto + título (mesma identidade do carrossel)
  render.sh     # Chrome headless → saida/video/<pasta>/<nome>.png + <nome>-grid.jpg (prévia, não versionar); padrão video1/capa-01-v2
  img/capa.jpg  # foto usada na capa
roteiros/     # roteiros de trabalho (versionado)
  serie-6-dias/   # série de 3 Reels narrados pela Isabela (dias 1-2, 3-5, 6-encontro): roteiro.md, README.md (status e como continuar) + painéis de mídia por episódio
  2-anos-adocao/  # plano de volta do perfil + 2 anos de adoção (16/12): plano.md (fatos da adoção, dos 6 lares temporários e o calendário),
                  # plano.html → plano-2-anos-zoe.pdf (o PDF enviado à equipe: Isabela, Guilherme e Gabriela)
perdidos/     # artes recebidas de animais desaparecidos ou encontrados (ex.: garibaldi.jpeg, bob.jpeg, thor.jpeg, bola.jpeg, vila-luiza-1..3.jpeg, bidi.jpeg, bidi-print.jpeg, chiquinha-1..2.jpeg)
templates/    # templates reutilizáveis na identidade da Zoe, sem o nome escrito (versionado)
  fonts/        # Poppins + Caveat compartilhadas pelos templates
  desaparecidos/  # alerta de desaparecido: feed 1080x1350 + Stories 1080x1920 do mesmo index.html
    index.html    # fundo lilás, degradê ink, tag em caixa ink, nomes em Caveat, telefone em caixa rosa
                  # telefone 62 px (68 no Story) com o ícone oficial do WhatsApp em 1,1em (altura dos parênteses); no Story, tag em top 225 e texto a 210 px do pé
    render.sh     # Chrome headless → saida/<nome>-feed.png e saida/<nome>-story.png (ex.: ./render.sh garibaldi-masha); usa <nome>.html se existir
    bob.html      # variante com foto comum no topo (em vez do recorte) e linha extra de características (caso Bob)
    thor.html     # variante com o recorte de corpo inteiro à direita e, no lilás à esquerda, nome + apelo (caso Thor); contato por telefone
    bola.html     # variante com a foto original no alto (cabeça à esquerda → tag à direita no feed) e contato por direct do Instagram (caso Bola)
    bidi.html     # variante com a foto original pequena (450 px) inteira, sem retoque, num cartão com sombra rosa sobre o lilás
                  # (não sangra nem é ampliada demais), nome à mão no canto da foto, contato por telefone (caso Bidi)
    bola-encontrada.html # aviso de "encontrada" (Stories + feed): tudo lilás, tag rosa com sombra ink, foto em cartão com sombra rosa,
                  # texto em ink e comentário à mão da Zoe; modelo para os próximos reencontros (destaque "Em casa")
    chiquinha.html # variante com o recorte dela INTEIRO à esquerda, assentado reto na divisa do bloco ink (sem degradê nem nada
                  # por cima), nome + apelo no lilás à direita (como o Thor); a caixinha da arte vira nota creme no mesmo lugar
    chiquinha-vista.html # 2º Story do caso: a foto de onde ela foi vista (tag "Ela foi vista"), sangrada, sem a caixa de texto
    encontrado-vila-luiza.html # aviso de cachorro ENCONTRADO sem tutor conhecido (Stories + feed): tag ink "Cachorro encontrado",
                  # foto em polaroide inclinada (borda creme, "você me conhece?" à mão) atravessando do lilás para o bloco ink,
                  # anel rosa na marca de identificação ligado a um detalhe ampliado em círculo; modelo para os próximos (destaque "Perdidos")
    bidi-encontrado.html # aviso de "encontrado" do Bidi no modelo do bola-encontrada.html, adaptado a uma foto em pé
                  # (cartão centrado e mais estreito via --fw, cortado embaixo com aspect-ratio)
    recorte.py    # recorta os cães da arte recebida (rembg + opencv num venv temporário) → img/
    recorte_thor.py # recorte do Thor: foto de 371 px ampliada 4x com EDSR (opencv-contrib) + rembg + limpeza da borda → img/thor.png
    foto_bola.py  # foto da Bola tirada do print do Story: apaga a sirene da arte (inpaint no piso) + EDSR 4x → img/bola.jpg
    foto_chiquinha.py # fotos da Chiquinha: recorte dela inteira (rembg, sem o sofá entre as patas e no ombro, nada reconstruído)
                  # e a foto da rua abaixo da caixa de texto, com uma arrumadinha leve → img/chiquinha.png e img/chiquinha-vista.jpg
    foto_vila_luiza.py # fotos do cachorro da Vila Luiza tiradas dos prints (sem a interface do Instagram) → img/vila-luiza.jpg e -olho.jpg
    foto_bidi.py  # foto do Bidi tirada de dentro da moldura azul da arte, só recorte (sem retoque) → img/bidi.png
    foto_bidi_encontrado.py # foto do Bidi para o aviso de encontrado, tirada do print do alerta (perdidos/bidi-print.jpeg):
                  # apaga os cantos e o nome à mão (inpaint) → img/bidi-encontrado.jpg
  destaques/      # capas dos destaques do Instagram: 1080x1920, fundo lilás, ícone ink com sombra rosa, sem texto
    index.html    # uma <section class="capa" id="..." data-nome="..."> por capa: A Zoe (carinha), 6 dias (calendário),
                  # Perdidos (lupa com pata), Em casa (casinha com coração), Dicas (lâmpada com pata), Adoção (coração com pata)
    render.sh     # Chrome headless → saida/<id>.png + saida/_preview.png (a fileira como aparece no perfil, com os nomes)
  dicas/          # Stories de dica (pilar UTILIDADE), 1080x1920: lilás com ilustração no estilo dos destaques + comentário à mão da Zoe,
                  # degradê ink com título, lista numerada (caixas rosa) e alerta; tag em top 225, texto a ~210 px do pé
    dica.css      # estilos compartilhados (altura/centro da ilustração por Story via --ih/--ix)
    tapete-de-lambida.html  # 2 Stories: 1) benefícios (Zoe lambendo o tapete) 2) o que colocar + congelar (tapete com recheio e floco de neve)
                  # assunto novo → <nome>.html com uma <section class="card"> por Story, na ordem em que vão ao ar
    render.sh     # Chrome headless → saida/<nome>-1.png, -2.png... (ex.: ./render.sh tapete-de-lambida)
  lar-temporario/ # Stories (1080x1920) da série dos 6 lares temporários que a casa fez antes da Zoe, um por dia
    lar-temporario.html # visual de ÁLBUM DE LEMBRANÇAS (creme, polaroide com fita lilás, nome à mão e carimbo "ADOTADO" na borda),
                  # de propósito diferente dos alertas de desaparecido/encontrado, para ninguém achar que estão para adoção hoje.
                  # 1º Story = abertura "Antes de mim, minha casa foi lar temporário de outros 6 cachorrinhos. Todos já foram adotados."
    fotos.py      # drive/lares temporários → img/1..6.jpg (corta o pé no Theodor; fundo do Heitor levemente desfocado com rembg; Mocca em 4:5)
    render.sh     # → saida/lar-temporario-1..7.png (1 = abertura) + o guia de marcações em saida/lar-temporario-legendas.txt
  wrapped/        # "Zoe Wrapped 2026": 10 Stories 1080x1920 na onda das retrospectivas de fim de ano (sem marca/cores do Spotify),
    wrapped.html  # um dado por tela em blocos ink/lilás/rosa/creme; 10º = modelo "O wrapped do meu pet" para os seguidores
    render.sh     # → saida/wrapped-1..10.png (./render.sh wrapped) + saida/wrapped-legendas.txt (marcações e TikTok)
  contagem/       # Stories da contagem para os 2 anos de casa (7 a 15/12): "Faltam 9 dias" … "Falta 1 dia", número rosa + polaroide
    contagem.html # uma foto antiga por dia (dia da adoção, em ordem) com comentário à mão; as duas últimas são de 2026
    render.sh     # → saida/contagem-1.png (faltam 9, 7/12) … contagem-9.png (falta 1, 15/12)
  presente/       # Stories do "presente de aniversário" da Zoe (11/12, vale até 16/12): em vez de presente, 3 ONGs de confiança
    presente.html # (lar temporário ou doação de qualquer valor, PIX só no perfil das ONGs; dinheiro nunca passa pela Zoe)
    render.sh     # → saida/presente-1..3.png + saida/presente-legendas.txt (marcações)
  natal/          # Stories "O Natal da Zoe" (véspera, 24/12): fotos reais de dez/2026 em tela cheia com degradê ink no alto,
    natal.html    # tag lilás com sombra rosa; o texto fica no bloco ink e a foto começa abaixo dele (nada sobre o rosto da Zoe);
                  # 1) 3º Natal em casa 2) quase longe de casa 3) Feliz Natal: polaroide + faixa para a figurinha de pergunta
    fotos.py      # Zoe archives (HEIC → jpg) → img/ (1 e 2: foto sem o alto, presa no pé; 3: quadrado da polaroide)
    render.sh     # → saida/natal-1..3.png + saida/natal-legendas.txt (guia de postagem)
  etiqueta/       # etiqueta dos saquinhos de petisco (lembrancinha da comemoração da volta da Zoe na creche), 9 x 5 cm, tudo em mm
    index.html    # lilás com a Zoe recortada (sombra rosa), tag "Voltei pra casa!", agradecimento, comentário à mão e caixa ink
                  # com o QR code + @souazoe.pf; o #hash escolhe o modo: #png, #grafica (2 mm de sangria) ou #folha (A4)
    render.sh     # Chrome headless → saida/etiqueta-petisco.png (300 dpi), -grafica.pdf (94 x 54 mm) e -a4.pdf (10 por folha, marcas de corte)
    recorte.py    # recorta a Zoe do IMG_7200 (print do Story da creche, em drive/instagram/apresentação␠) com rembg → img/zoe-creche.png
    qr.py         # QR code do Instagram (segno) → img/qr-instagram.svg
saida/        # renders finais (versionado), um agrupamento por peça
  carrossel/carrossel1/   # zoe-01..09.png + _preview.jpg (carrossel de apresentação)
  carrossel/carrossel2/   # zoe-01..09.png + _preview.jpg ("Antes de eu sumir, eu fui encontrada", a adoção)
  carrossel/carrossel4/   # zoe-01..08.png + _preview.jpg + legenda.txt ("O que a gente fez quando eu cheguei")
  carrossel/carrossel5/   # zoe-01..08.png + _preview.jpg + legenda.txt ("Dezembro Verde")
  carrossel/carrossel6/   # zoe-01..07.png + _preview.jpg + legenda.txt ("Animal não é presente surpresa")
  carrossel/carrossel7/   # zoe-01..09.png + _preview.jpg + legenda.txt ("Calor e hipertermia em cães e gatos")
  carrossel/carrossel3/   # zoe-01..07.png + _preview.jpg ("5 coisas que a gente faria diferente")
  video/video1/           # 01-como-encontraram-a-zoe-v2.mp4 + capa-01-v2.png: o Reel 01 PUBLICADO (build_01_v2.py + capa/)
                          # e 01-como-encontramos-a-zoe.mp4 + legendas-01.ass: a versão narrada (build_01.py), que não está em drive/posts/
  video/video3/           # 03-os-6-dias-parte-1.mp4 (+ -sem-musica.mp4) + legendas-03.ass + capa-03.png + legenda-03.txt (texto do post: Instagram e TikTok)
  video/video2/           # 02-tchau-cartaz.mp4 (+ -sem-musica.mp4, para usar áudio em alta no app) + capa-02.png + legendas-02.ass
  video/video4/           # 04-os-6-dias-parte-2.mp4 (+ -sem-musica.mp4) + legendas-04.ass + capa-04.png + legenda-04.txt (Instagram e TikTok)
  video/video6/           # 06-2-anos-de-zoe.mp4 (+ -sem-musica.mp4) + legendas-06.ass + capa-06.png + legenda-06.txt (Instagram e TikTok)
  video/video7/           # 07-medo-de-pedir-paz.mp4 (+ -sem-audio.mp4) + capa-07.png + legenda-07.txt (Instagram e TikTok)
  video/video5/           # 05-os-6-dias-parte-3.mp4 (+ -sem-musica.mp4) + legendas-05.ass + capa-05.png + legenda-05.txt (Instagram e TikTok)
```

Novas peças entram em `saida/carrossel/carrosselN/` e `saida/video/videoN/`, numeradas em sequência.

### Identidade visual (carrossel/index.html)

- Cores: `--ink #17131F`, `--cream #F6F1E9`, `--lilac #B9A7F3`, `--pink #EC4899`, `--muted #6E667A`.
- Tipografia: Poppins (400–800) nos títulos e no texto, Caveat para os comentários "manuscritos" da Zoe.
- Layouts: `.full` (foto inteira com degradê e texto embaixo), `.split` (foto em cima e painel de texto, altura via `--ph`), `.dark` e `.doc` (P&B com "REC", para material documental). Barra de progresso no topo.
- Reaproveitar esse template (copiar e adaptar) em novos carrosséis para manter o padrão.

### Reels (editor/build_01.py)

- Os cortes ficam sincronizados com as palavras da narração (lista `SHOTS`), com um pan lento em todos os takes.
- Legendas ASS: blocos de até 3 palavras, em caixa alta, Poppins ExtraBold, com a palavra ativa em amarelo e um gancho no topo nos primeiros segundos.
- Áudio: highpass + afftdn + loudnorm (-14 LUFS). Saída em H.264 CRF 18 com AAC 192k.
- Transcrição: faster-whisper num venv temporário (não está instalado globalmente), gerando uma lista `[{"w","s","e"}]`.
- Uso: `python3 editor/build_01.py editor/words-01.json editor/fonts`
- Tamanho de fonte no ASS: o `Fontsize` do libass é a altura da linha, não o "em". Na Poppins, a maiúscula tem ~0,41 × Fontsize (use 150–270 para títulos em 1080x1920).
- Reel 02 (sem narração): cortes no tempo da trilha própria (1 tempo = 0,5 s) e cada cartaz rasga num tempo forte. Primeiro `python editor/trilha_02.py audios/trilha-02.wav` (numpy+scipy num venv temporário), depois `python3 editor/build_02.py`. Lê direto de `drive/set26/`; as fotos (HEIC e o quadro único do IMG_8445) são convertidas para `videos/` na primeira execução.

## Sincronização do Google Drive (rclone)

A mídia vem do Google Drive e é sincronizada **manualmente, de tempos em tempos**, com o rclone. A pasta `drive/` não entra no git.

- Requisito: ter o `rclone` instalado (aqui em `~/.local/bin/rclone`) e um remote chamado **`gdrive`** configurado (somente leitura):
  ```sh
  rclone config create gdrive drive scope=drive.readonly   # abre o navegador para o login no Google
  ```
- Sincronizar (a raiz do remote corresponde a `drive/`):
  ```sh
  rclone copy gdrive: drive/ --transfers 8 -q
  ```
  Usar `copy`, não `sync`, para não apagar arquivos locais.
- Antes de procurar mídia nova, sugerir uma sincronização se o conteúdo parecer desatualizado.
- Atenção: o remote usa o client_id compartilhado do rclone, que será desativado em 2026. Se a sincronização parar, será preciso criar um client_id próprio no Google Cloud (https://rclone.org/drive/#making-your-own-client-id).
- Nunca copiar o token de `~/.config/rclone/rclone.conf` para dentro do projeto.

## Ferramentas

ffmpeg/ffprobe, python3 + Pillow, google-chrome (headless para os carrosséis), node/npx (MCP do Remotion em `.mcp.json` e skills do Remotion em `.claude/skills/`, caso algum vídeo seja feito em Remotion). Os arquivos HEIC/MOV do iPhone precisam ser convertidos antes do uso (o ffmpeg 7.1+ lê HEIC direto; os vídeos atuais são H.264 SDR, sem HDR).

No Windows (Git Bash), o ffmpeg e o rclone vêm do winget (`Gyan.FFmpeg`, `Rclone.Rclone`), e o Chrome fica em `C:\Program Files\Google\Chrome\Application\chrome.exe`. Os atalhos do winget ficam em `~/AppData/Local/Microsoft/WinGet/Links`, que pode não estar no PATH do Git Bash: `export PATH="$PATH:$HOME/AppData/Local/Microsoft/WinGet/Links"`. A data real de captura dos MOV/MP4 do iPhone está na tag `com.apple.quicktime.creationdate` (ffprobe). Os HEIC não trazem data legível, então vale a ordem da numeração IMG_XXXX. `build_01.py` e `render.sh` funcionam nos dois sistemas.

## Regras de trabalho

- Nunca inventar fatos da história da Zoe. Se faltar informação, perguntar.
- Alguns nomes de pastas do Drive têm caracteres especiais (`apresentação ` tem um espaço no final): sempre usar aspas nos caminhos. No Windows, o rclone grava esse espaço final como `␠` (U+2420), então a pasta local é `drive/instagram/apresentação␠`.
- Alertas de desaparecidos/encontrados: a foto do cachorro é a prioridade. Ele aparece inteiro e grande, sem cortar e sem nada por
  cima (degradê, nome e texto ficam fora dele). Não reconstruir partes escondidas: usar só o que foi enviado. Uma segunda foto
  (ex.: onde ele foi visto) vai num Story separado, nunca na mesma arte.
- **Datas de postagem viram evento na agenda.** Sempre que sugerir (ou mudar) uma data para postar algo, criar ou atualizar o evento
  na agenda Google **souazoe.pf** (conector Google Calendar; não é a agenda principal): título no padrão "📲 Postar …" (feed) ou
  "📱 Stories: …", horário de pico (ter, qua e sex, 18h–21h), lembrete de 30 min e, na descrição, o que é a peça, onde estão as
  artes no Drive ("artes prontas") e o que falta. Conferir antes os eventos já existentes para não duplicar nem chocar horários.
- Mídia bruta (drive/, videos/, audios/) não vai para o git. Renders finais em saida/ vão, assim como scripts, templates, fontes, imagens recortadas e documentos.
