# Lista curada (19/12/2026) dos projetos de PS4 desbloqueado no GitHub, explicados em PT-BR.
# selo: rec = recomendado | loja = recomendado e já está na nossa Loja | novo = novo/pouco testado
#       pc = roda no PC/celular | info = bom saber | cuidado = tem porém | nao = não use
# img: nome do arquivo em ../_site_ps4_jb/site/capas (ícone oficial) — se faltar, usa o avatar do dono.

SECOES = [
 ('base', '🔓', 'Base do desbloqueio', 'O que faz o PS4 aceitar coisas de fora. O desbloqueio em si fica na nossa página <a href="https://luisgabriel102.github.io/ps4/desbloqueio/">/desbloqueio</a>.'),
 ('plugins', '🧩', 'Plugins do GoldHEN', 'Pedacinhos de código que entram no jogo antes dele abrir: FPS, botões, idioma, trocar arquivos.'),
 ('trapacas', '🎯', 'Trapaças e patches', 'Vida infinita, dinheiro, 60 FPS. Tudo pelo menu do GoldHEN.'),
 ('saves', '💾', 'Saves', 'Guardar, restaurar e mexer nos seus saves.'),
 ('instalar', '📦', 'Instalar e organizar', 'Lojas, instaladores e menus de jogos.'),
 ('emu', '🕹️', 'Emuladores', 'Outros consoles rodando no PS4. Os jogos têm que ser seus (cópia do seu disco/cartucho).'),
 ('video', '📺', 'Vídeo, nuvem e jogar à distância', 'YouTube, jogos na nuvem e o PS4 em outra tela.'),
 ('ports', '🏗️', 'Jogos livres feitos para o PS4', 'Jogos gratuitos/abertos que ganharam versão de PS4.'),
 ('pc', '🛠️', 'Para criar e traduzir (no PC)', 'O que a gente usa para montar a Loja, os mods e as traduções.'),
 ('linux', '🐧', 'Linux no PS4', 'Transformar o PS4 num computador. Avançado.'),
 ('nao', '🚫', 'Não use', 'Pirataria, golpe, vírus ou ban. Estão aqui para você reconhecer e fugir.'),
]

P = [
 # ---------- base ----------
 ('base','GoldHEN/GoldHEN','rec',None,'GoldHEN',
  'O coração do desbloqueio. Liga o modo caseiro e traz o menu do GoldHEN: trapaças, plugins, FTP e instalar jogos e apps de fora.',
  'É o que roda no seu PS4 hoje.'),
 ('base','GoldHEN/GoldHEN_Plugins_SDK','pc',None,'Kit de plugins',
  'Kit para programadores criarem plugins novos. Se um dia fizermos um plugin nosso, é com ele.', None),
 ('base','Al-Azif/ps4-exploit-host','info',None,'Exploit Host',
  'Servidor para hospedar a página de desbloqueio na sua rede. A gente já tem a nossa página, então não precisa.', None),

 # ---------- plugins ----------
 ('plugins','GoldHEN/GoldHEN_Plugins_Repository','rec',None,'Plugins oficiais',
  'Os plugins oficiais: <b>AFR</b> (troca arquivos do jogo sem reinstalar: é assim que a Loja vai pôr os nossos mods), <b>Game Patch</b> (60 FPS e correções), tirar limite de FPS, forçar 1080p, remapear botões e zona morta, tirar a marca d\'água do compartilhar.',
  'Já está no nosso Drive (versão 1.210).'),
 ('plugins','Jorditomasg/ps4-game-language','loja','app-idioma.png','Game Language',
  'Escolhe em que idioma cada jogo abre, pela região do jogo. Resolve o caso clássico: jogo europeu abrindo em português de Portugal ou em inglês. Ele instala o próprio plugin sozinho.',
  'Conferido: sem vírus e não usa a internet.'),
 ('plugins','ezecernadas/goldhen-plugin-manager','loja','app-plugins.png','Gerenciador de Plugins',
  'Liga e desliga plugins por jogo, com caixinhas, sem editar arquivo pelo FTP. Também ajusta o controle (zona morta, botões, vibração) e o idioma forçado.',
  'Conferido: sem vírus; só fala com o GitHub.'),
 ('plugins','indrasundanese/PS4-Plugins-Manager','cuidado',None,'Plugins Manager (outro)',
  'Faz quase o mesmo que o de cima, mas a licença não está clara. Preferimos o outro.', 'Conferido: sem vírus.'),
 ('plugins','crucifix86/xbox_controller_plugin','novo',None,'Controle de Xbox',
  'Faz controle de Xbox 360 com fio funcionar nos jogos.', 'Sem vírus. Não serve pra você (usa o controle do PS4).'),
 ('plugins','pushkar97/gyro-aim-plugin','novo',None,'Mira pelo giroscópio',
  'Mirar inclinando o controle, como no Switch, em jogos que não têm isso.', 'Sem vírus; ainda versão 0.0.2.'),
 ('plugins','xfangfang/remotePad','novo',None,'remotePad',
  'Usa outros aparelhos como controles extras para jogar em vários na mesma tela. Ainda em construção.', None),

 # ---------- trapaças ----------
 ('trapacas','GoldHEN/GoldHEN_Cheat_Repository','rec',None,'Banco de trapaças',
  'Trapaças de mais de 1.700 jogos, prontas para o menu do GoldHEN.', None),
 ('trapacas','bucanero/PS4CheatsManager','loja','app-trapacas.png','Gerenciador de Trapaças',
  'Baixa, atualiza e liga as trapaças e os patches de cada jogo, tudo pelo controle.', 'Conferido: sem vírus.'),
 ('trapacas','GoldHEN/GoldHEN_Patch_Repository','rec',None,'Patches (60 FPS)',
  'Patches que destravam 60 FPS, mudam resolução e corrigem coisas. Funciona com o plugin Game Patch.', 'Arquivado, mas ainda funciona.'),
 ('trapacas','GoldHEN/GoldHEN_Cheat_Manager','info',None,'Cheat Manager (antigo)',
  'O gerenciador antigo de trapaças. O do bucanero, acima, é mais novo.', None),
 ('trapacas','avan06/PS4CheaterNeo','pc',None,'PS4 Cheater Neo',
  'No PC: procura na memória do jogo para você criar a sua própria trapaça. Precisa do ps4debug.', None),
 ('trapacas','GoldHEN/ps4debug','pc',None,'ps4debug',
  'Deixa o PC olhar a memória do PS4 enquanto o jogo roda. É a base das ferramentas de criar trapaça.', None),

 # ---------- saves ----------
 ('saves','bucanero/apollo-ps4','loja','app-apollo.png','Apollo',
  'Copia os seus saves para o pendrive e de volta, aplica trapaças em save e troca save entre contas.', 'Já estava na Loja.'),
 ('saves','hzhreal/HTOS','pc',None,'HTOS',
  'Robô do Discord e programa que usa um PS4 desbloqueado para abrir e mexer em saves. Para quem quer ir fundo.', None),

 # ---------- instalar ----------
 ('instalar','AldySan/ps4_remote_pkg_installer_nextgen','loja','app-instalador.png','Instalador (RPI NextGen)',
  'Recebe o pedido de instalação pela rede e baixa o jogo direto no PS4. É o motor da nossa Loja.', None),
 ('instalar','LightningMods/Itemzflow','rec',None,'Itemzflow',
  'Menu de jogos bonito, no lugar da tela inicial: capas, organizar, ligar patches e trapaças.', 'O instalador sai pelo site do autor.'),
 ('instalar','LightningMods/PS4-Store','rec',None,'Homebrew Store',
  'A loja de apps caseiros mais conhecida. Só tem homebrew (apps gratuitos), não jogos comerciais.', None),
 ('instalar','ItsJokerZz/FPKGi','cuidado',None,'FPKGi',
  'Instalador por listas. O app em si é bom, mas quase todas as listas que circulam por aí são de jogos piratas. A gente usa com a NOSSA lista.', None),
 ('instalar','kelvinries/PS4-Download-Manager','novo',None,'PS4 Download Manager',
  'Feito por brasileiro: baixa e instala pacotes mandando pelo celular ou pelo PC.', 'Ainda não testamos.'),
 ('instalar','pinkyBOZZ/PS-Package-Pusher','novo',None,'PS Package Pusher',
  'No PC (Windows): arrasta o arquivo e ele manda pro PS4 instalar.', 'Ainda não testamos.'),
 ('instalar','felipebasurto/Lodestar-PS4','novo',None,'Lodestar',
  'Organiza e instala pacotes que estão no pendrive.', 'Ainda não testamos.'),

 # ---------- emuladores ----------
 ('emu','iHaiDeeZ/M33','loja','app-psp.png','M33 (PSP)',
  'O emulador PPSSPP no PS4: jogos de PSP com estados salvos, trapaças e até o menu original do PSP.', 'Conferido: sem vírus. Os jogos têm que ser seus.'),
 ('emu','felipebasurto/caliza','novo',None,'Caliza (PS2)',
  'Emulador de PlayStation 2, feito a partir do PCSX2.', 'Sem vírus, mas é muito novo (versão 0.7).'),
 ('emu','iHaiDeeZ/rcps3','novo',None,'RPCS3 (PS3)',
  'Emulador de PS3 adaptado para o PS4. Experimental: o PS4 é fraco para isso.', 'Sem vírus.'),
 ('emu','arturofuentes1988/EmuSuNi','cuidado',None,'EmuSuNi',
  '20 consoles retrô num app só. MAS vem com um baixador de jogos pirata embutido ("JackSparrow", puxa do MEGA) e chat que passa pelo servidor do autor.', 'Sem vírus, mas não pusemos na Loja.'),

 # ---------- vídeo ----------
 ('video','LowganDev/PlaytubePS4','loja','app-youtube.png','Playtube',
  'YouTube sem propaganda: pula patrocínio e enrolação (SponsorBlock), capítulos, baixar vídeo para ver depois. Conta Google é opcional.', 'Conferido: sem vírus.'),
 ('video','chiaki-ng/chiaki-ng','pc',None,'chiaki-ng',
  'No PC ou celular: joga o seu PS4 em outra tela pela rede (Remote Play aberto).', None),
 ('video','asp11edgr/XCloud4','novo',None,'XCloud4',
  'Jogos do Xbox pela nuvem no PS4. Precisa de Game Pass Ultimate e de entrar com a conta Microsoft dentro do app.', 'Sem vírus; não pusemos (pede senha de conta).'),
 ('video','iHaiDeeZ/OpenNOW-PS4','novo',None,'OpenNOW',
  'GeForce NOW (jogos de PC pela nuvem) no PS4. Precisa de conta NVIDIA.', 'Sem vírus; não pusemos.'),
 ('video','SirHumza/orbisRPC','info',None,'orbisRPC',
  'Mostra no Discord o jogo que você está jogando no PS4.', 'Arquivado.'),

 # ---------- ports ----------
 ('ports','iHaiDeeZ/SRB2-PS4','novo',None,'Sonic Robo Blast 2',
  'Jogo de fã do Sonic, gratuito e aberto, rodando no PS4.', None),
 ('ports','Andrewst22/xash3d-ps4-port','novo',None,'Xash3D',
  'Motor que roda Half-Life e mods dele. Precisa dos arquivos do seu Half-Life.', None),

 # ---------- pc ----------
 ('pc','OpenOrbis/OpenOrbis-PS4-Toolchain','rec',None,'OpenOrbis',
  'Kit para criar apps de PS4 sem o kit oficial da Sony. A nossa Loja do Gabriel foi feita com ele.', None),
 ('pc','maxton/LibOrbisPkg','rec',None,'LibOrbisPkg',
  'Abre e monta arquivos PKG do PS4. É a base das nossas ferramentas de tradução (montar e conferir os jogos).', None),
 ('pc','shadps4-emu/shadPS4','pc',None,'shadPS4',
  'Emulador de PS4 no PC. Curiosidade: precisa de PC forte (o seu tem 8 GB, fica pesado).', None),
 ('pc','PS4-OpenGNM/opengnm','novo',None,'OpenGNM',
  'Biblioteca de gráficos aberta para programadores de PS4.', None),

 # ---------- linux ----------
 ('linux','valentinbreiz/PS4-Linux-Loader','info',None,'PS4 Linux Loader',
  'Liga o Linux no PS4. Projeto antigo, para versões velhas do sistema.', None),
 ('linux','ps4boot/ps4-linux-payloads-archive','novo',None,'Payloads de Linux',
  'Arquivos para ligar o Linux em versões mais novas do sistema.', None),

 # ---------- não use ----------
 ('nao','lastrowcritic/null-store-ps4','nao',None,'null-store',
  'Catálogo de jogos por torrent. Pirataria.', None),
 ('nao','Xyhlo/SSPI','nao',None,'SSPI',
  'Busca jogos em "fontes da comunidade" e serviços de download pago. Pirataria, e o código é fechado.', None),
 ('nao','OptiTronOffical/FPKGI-Data-package','nao',None,'Listas de jogos',
  'Listas com centenas de jogos para o FPKGi. Pirataria.', None),
 ('nao','iHaiDeeZ/SMW','nao',None,'"Jogos da Nintendo no PS4"',
  'Mario Wonder, Smash, Zelda e Max Payne 3 "recompilados" para o PS4 (mesmo autor tem vários). Precisam dos arquivos desses jogos de outro console e têm risco jurídico.', None),
 ('nao','InsulinEngine/InsulinGTAV','nao',None,'Menu de GTA V',
  'Menu de trapaça para GTA. No online dá banimento.', None),
 ('nao','ps4-ftp-client-access-payload-windows/patch','nao',None,'"Conserto de FTP"',
  'Golpe típico: conta com 0 estrelas, nome comprido e promessa de "controle total". Esse tipo de projeto costuma trazer vírus para o PC.', None),
]

COMECE = [
 ('Mudar o idioma de um jogo (PT-PT → PT-BR)', 'Game Language', 'app-idioma.png'),
 ('Ligar/desligar plugins sem FTP', 'Gerenciador de Plugins', 'app-plugins.png'),
 ('Trapaças e 60 FPS', 'Gerenciador de Trapaças', 'app-trapacas.png'),
 ('Backup dos saves', 'Apollo', 'app-apollo.png'),
 ('YouTube sem propaganda', 'Playtube', 'app-youtube.png'),
 ('Jogar PSP', 'M33', 'app-psp.png'),
 ('Instalar os nossos jogos e mods', 'Loja do Gabriel', 'app-loja.png'),
]

GLOSSARIO = [
 ('GoldHEN', 'O programa que desbloqueia o PS4 até ele desligar.'),
 ('Homebrew', 'App caseiro, feito por fãs, de graça.'),
 ('PKG', 'O "instalador" de um jogo ou app de PS4.'),
 ('Plugin', 'Código pequeno que o GoldHEN põe dentro do jogo antes de ele abrir.'),
 ('AFR', 'Plugin que faz o jogo ler os nossos arquivos no lugar dos dele: mod sem reinstalar.'),
 ('Patch', 'Correção. No GoldHEN, os patches mudam FPS, resolução etc.'),
 ('FTP', 'Jeito de mandar arquivos do PC/celular para o PS4 pela rede.'),
 ('Release', 'A aba do GitHub onde fica o arquivo pronto para baixar.'),
 ('★ Estrelas', 'Quantas pessoas marcaram o projeto. Mais estrelas = mais confiável.'),
]
