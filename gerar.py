# Gera index.html da página "PS4 no GitHub". Uso: python -I gerar.py [--sem-rede]
# Lê dados.py, busca estrelas/datas pelo `gh api` (cache em dados_github.json), baixa avatares para img/.
import json, os, sys, subprocess, html, shutil, urllib.request, datetime
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import dados
CAPAS = os.path.join(os.path.dirname(AQUI), '_site_ps4_jb', 'site', 'capas')
IMG = os.path.join(AQUI, 'img'); os.makedirs(IMG, exist_ok=True)
CACHE = os.path.join(AQUI, 'dados_github.json')
meta = json.load(open(CACHE, encoding='utf-8')) if os.path.exists(CACHE) else {}
SEM_REDE = '--sem-rede' in sys.argv

def gh(repo):
    r = subprocess.run(['gh', 'api', 'repos/' + repo, '-q',
        '{s:.stargazers_count,p:.pushed_at,a:.archived,o:.owner.login,av:.owner.avatar_url,d:.description,l:(.license.spdx_id // "")}'],
        capture_output=True, text=True, encoding='utf-8')
    if r.returncode: print('  ERRO', repo, r.stderr.strip()[:120]); return None
    return json.loads(r.stdout)

for sec, repo, *_ in dados.P:
    if SEM_REDE and repo in meta: continue
    m = gh(repo)
    if m: meta[repo] = m
json.dump(meta, open(CACHE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

def imagem(repo, img):
    if img and os.path.exists(os.path.join(CAPAS, img)):
        shutil.copy(os.path.join(CAPAS, img), os.path.join(IMG, img)); return 'img/' + img
    m = meta.get(repo)
    if not m: return ''
    nome = 'av_' + m['o'].lower() + '.png'
    dest = os.path.join(IMG, nome)
    if not os.path.exists(dest) and not SEM_REDE:
        try:
            with urllib.request.urlopen(m['av'] + ('&' if '?' in m['av'] else '?') + 's=120', timeout=30) as r: open(dest, 'wb').write(r.read())
        except Exception as e: print('  avatar falhou', repo, e); return ''
    return 'img/' + nome

SELO = {'loja': ('🏪 Na nossa Loja', 'loja'), 'rec': ('✅ Recomendado', 'rec'), 'pc': ('💻 No PC/celular', 'pc'),
        'novo': ('🧪 Novo / em teste', 'novo'), 'info': ('ℹ️ Bom saber', 'info'), 'cuidado': ('⚠️ Cuidado', 'cuidado'),
        'nao': ('🚫 Não use', 'nao')}
HOJE = datetime.date(2026, 12, 19)
def quando(p):
    if not p: return ''
    d = (HOJE - datetime.date.fromisoformat(p[:10])).days
    if d <= 1: return 'atualizado hoje'
    if d < 31: return f'atualizado há {d} dias'
    if d < 365: return f'atualizado há {d // 30} {"mês" if d // 30 == 1 else "meses"}'
    return f'atualizado há {d // 365} {"ano" if d // 365 == 1 else "anos"}'
def estrelas(n):
    return f'{n / 1000:.1f} mil'.replace('.', ',') if n >= 1000 else str(n)

e = html.escape
cards = {s[0]: [] for s in dados.SECOES}
for sec, repo, selo, img, nome, txt, obs in dados.P:
    m = meta.get(repo, {})
    st, cl = SELO[selo]
    im = imagem(repo, img)
    arq = ' · arquivado' if m.get('a') else ''
    link = '' if selo == 'nao' else f'<a class="gh" href="https://github.com/{e(repo)}" target="_blank" rel="noopener">Abrir no GitHub ↗</a>'
    loja = '<a class="bt-loja" href="http://loja-ps4.volley-sync.workers.dev/">🏪 Ver na Loja</a>' if selo == 'loja' else ''
    busca = e(' '.join([nome, repo, txt, obs or '', st]).lower(), quote=True)
    cards[sec].append(f'''<article class="card s-{cl}" data-selo="{cl}" data-busca="{busca}">
 <div class="topo">{f'<img src="{im}" alt="" loading="lazy">' if im else '<div class="sem">📦</div>'}
  <div><h3>{e(nome)}</h3><div class="repo">{e(repo)}</div><span class="selo {cl}">{st}</span></div></div>
 <p>{txt}</p>{f'<p class="obs">🔎 {obs}</p>' if obs else ''}
 <div class="rodape"><span>⭐ {estrelas(m.get("s", 0))} · {quando(m.get("p"))}{arq}</span>{loja}{link}</div>
</article>''')

nav = ''.join(f'<a href="#{s[0]}">{s[1]} {e(s[2])}</a>' for s in dados.SECOES)
secoes = ''.join(f'''<section id="{s[0]}"><h2>{s[1]} {e(s[2])} <small>{len(cards[s[0]])}</small></h2><p class="desc">{s[3]}</p>
<div class="grade">{''.join(cards[s[0]])}</div></section>''' for s in dados.SECOES)
comece = ''.join(f'<a class="qq" href="#" data-q="{e(n.lower(), quote=True)}"><img src="img/{i}" alt=""><span><b>{e(q)}</b><br>{e(n)}</span></a>'
                 for q, n, i in dados.COMECE if os.path.exists(os.path.join(CAPAS, i)) and not shutil.copy(os.path.join(CAPAS, i), os.path.join(IMG, i)) is None)
glos = ''.join(f'<div><b>{e(a)}</b> {e(b)}</div>' for a, b in dados.GLOSSARIO)
total = len(dados.P); nloja = sum(1 for p in dados.P if p[2] == 'loja')

H = f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>PS4 no GitHub — guia explicado</title>
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🎮</text></svg>">
<style>
:root{{--f:#0d0b08;--c:#1a1610;--c2:#231d14;--o:#e8b64a;--o2:#ffd77a;--t:#f3ead8;--t2:#b9ab90;--b:#3a3020}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}
body{{margin:0;background:radial-gradient(ellipse at top,#2a1f0d 0,var(--f) 60%) fixed;color:var(--t);font:16px/1.5 system-ui,Segoe UI,Roboto,sans-serif}}
header{{padding:28px 16px 10px;text-align:center}}
h1{{margin:0;font-size:30px;background:linear-gradient(90deg,var(--o2),var(--o),#c98a1a);-webkit-background-clip:text;background-clip:text;color:transparent}}
.sub{{color:var(--t2);margin:6px 0 0}}
.voltar{{display:inline-block;margin-top:10px;color:var(--o2);text-decoration:none;font-size:14px}}
.barra{{position:sticky;top:0;z-index:5;background:rgba(13,11,8,.94);backdrop-filter:blur(6px);padding:10px 12px;border-bottom:1px solid var(--b)}}
#q{{width:100%;padding:12px 14px;border-radius:12px;border:1px solid var(--b);background:var(--c);color:var(--t);font-size:16px}}
.chips{{display:flex;gap:6px;overflow-x:auto;padding-top:8px;scrollbar-width:none}}
.chip{{flex:none;border:1px solid var(--b);background:var(--c);color:var(--t);padding:7px 12px;border-radius:999px;font-size:14px;cursor:pointer}}
.chip.on{{background:var(--o);color:#1b1206;border-color:var(--o);font-weight:700}}
nav{{display:flex;gap:6px;overflow-x:auto;padding:10px 12px;scrollbar-width:none}}
nav a{{flex:none;color:var(--t);text-decoration:none;background:var(--c2);border:1px solid var(--b);padding:6px 11px;border-radius:10px;font-size:14px}}
main{{max-width:1100px;margin:0 auto;padding:0 12px 40px}}
.caixa{{background:var(--c);border:1px solid var(--b);border-radius:16px;padding:14px;margin:14px 0}}
.caixa h2{{margin:0 0 10px;font-size:19px;color:var(--o2)}}
.qqs{{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:8px}}
.qq{{display:flex;gap:10px;align-items:center;background:var(--c2);border:1px solid var(--b);border-radius:12px;padding:8px;color:var(--t);text-decoration:none;font-size:14px}}
.qq img{{width:46px;height:46px;border-radius:10px}}
.qq b{{color:var(--o2)}}
section h2{{font-size:22px;margin:26px 0 2px}}section h2 small{{font-size:13px;color:var(--t2);background:var(--c2);padding:2px 8px;border-radius:999px;vertical-align:middle}}
.desc{{color:var(--t2);margin:0 0 10px}}.desc a{{color:var(--o2)}}
.grade{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:10px}}
.card{{background:var(--c);border:1px solid var(--b);border-radius:16px;padding:14px;display:flex;flex-direction:column;transition:transform .15s}}
.card:hover{{transform:translateY(-2px)}}
.s-loja,.s-rec{{border-color:#5a7a2a}}.s-loja{{box-shadow:0 0 0 1px #e8b64a55 inset}}.s-nao{{border-color:#7a2a2a;background:#1d1010}}.s-cuidado{{border-color:#7a5a1a}}
.topo{{display:flex;gap:12px;align-items:center}}
.topo img,.sem{{width:58px;height:58px;border-radius:14px;flex:none;object-fit:cover;background:var(--c2)}}.sem{{display:grid;place-items:center;font-size:28px}}
.s-nao .topo img{{filter:grayscale(1) brightness(.7)}}
h3{{margin:0;font-size:18px}}.repo{{color:var(--t2);font-size:12px;word-break:break-all}}
.selo{{display:inline-block;margin-top:4px;font-size:12px;padding:2px 8px;border-radius:999px;font-weight:700}}
.selo.loja{{background:var(--o);color:#1b1206}}.selo.rec{{background:#2f4a14;color:#c8f08a}}.selo.pc{{background:#14324a;color:#9ad2ff}}
.selo.novo{{background:#3a2a4a;color:#dcc0ff}}.selo.info{{background:#2a2a2a;color:#ddd}}.selo.cuidado{{background:#4a3410;color:#ffd27a}}.selo.nao{{background:#4a1414;color:#ffb0b0}}
.card p{{margin:10px 0 0;font-size:15px}}.obs{{color:var(--o2);font-size:14px!important}}
.rodape{{margin-top:auto;padding-top:10px;display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;font-size:13px;color:var(--t2)}}
.gh,.bt-loja{{text-decoration:none;padding:6px 10px;border-radius:10px;font-weight:700}}
.gh{{color:var(--t);background:var(--c2);border:1px solid var(--b)}}.bt-loja{{color:#1b1206;background:var(--o)}}
.glos{{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:6px 14px;font-size:14px}}.glos b{{color:var(--o2)}}
.vazio{{display:none;text-align:center;color:var(--t2);padding:30px}}
footer{{text-align:center;color:var(--t2);font-size:13px;padding:20px}}
.esc{{display:none!important}}
</style></head><body>
<header><h1>🎮 PS4 no GitHub</h1>
<p class="sub">{total} projetos do PS4 desbloqueado explicados em português · {nloja} já estão na nossa Loja · todos os da Loja conferidos contra vírus</p>
<a class="voltar" href="https://luisgabriel102.github.io/ps4/">← Voltar à Central do PS4</a></header>
<div class="barra"><input id="q" type="search" placeholder="🔎 Procurar (ex.: save, idioma, PSP, trapaça)">
<div class="chips"><button class="chip on" data-f="">Todos</button><button class="chip" data-f="loja">🏪 Na Loja</button><button class="chip" data-f="rec">✅ Recomendados</button><button class="chip" data-f="novo">🧪 Novos</button><button class="chip" data-f="pc">💻 No PC</button><button class="chip" data-f="cuidado">⚠️ Cuidado</button><button class="chip" data-f="nao">🚫 Não use</button></div></div>
<nav>{nav}</nav>
<main>
<div class="caixa"><h2>⚡ Comece aqui: eu quero…</h2><div class="qqs">{comece}</div></div>
{secoes}
<p class="vazio" id="vazio">Nada com esse nome. Tenta outra palavra 🙂</p>
<div class="caixa"><h2>📖 Palavras difíceis</h2><div class="glos">{glos}</div></div>
<div class="caixa"><h2>🛡️ Como a gente confere um app novo</h2>
<p>1️⃣ Baixa só da aba <b>Releases</b> do projeto, nunca de site de terceiros. 2️⃣ Passa o antivírus do Windows. 3️⃣ Abre o pacote e lista <b>com quais sites ele conversa</b>. 4️⃣ Olha de perto qualquer coisa estranha. Só então vai pra Loja.</p>
<p>🚩 Sinais de golpe: 0 estrelas, conta criada ontem, nome comprido cheio de palavras ("fix", "unlock", "full access"), arquivo .exe para "consertar" o PS4.</p></div>
</main>
<footer>Feito para o Gabriel · levantamento de 19/12/2026 · uso caseiro</footer>
<script>
var f='',q=document.getElementById('q'),cs=document.querySelectorAll('.card'),ch=document.querySelectorAll('.chip'),ss=document.querySelectorAll('main section');
function filtra(){{var t=q.value.toLowerCase().trim(),n=0;
for(var i=0;i<cs.length;i++){{var c=cs[i],ok=(!f||c.getAttribute('data-selo')==f||(f=='rec'&&c.getAttribute('data-selo')=='loja'))&&(!t||c.getAttribute('data-busca').indexOf(t)>=0);c.classList.toggle('esc',!ok);if(ok)n++;}}
for(var j=0;j<ss.length;j++){{ss[j].classList.toggle('esc',!ss[j].querySelector('.card:not(.esc)'));}}
document.getElementById('vazio').style.display=n?'none':'block';}}
q.addEventListener('input',filtra);
for(var k=0;k<ch.length;k++)ch[k].addEventListener('click',function(){{for(var z=0;z<ch.length;z++)ch[z].classList.remove('on');this.classList.add('on');f=this.getAttribute('data-f');filtra();}});
var qq=document.querySelectorAll('.qq');for(var m=0;m<qq.length;m++)qq[m].addEventListener('click',function(ev){{ev.preventDefault();q.value=this.getAttribute('data-q');filtra();window.scrollTo(0,document.querySelector('main').offsetTop);}});
</script></body></html>'''
open(os.path.join(AQUI, 'index.html'), 'w', encoding='utf-8').write(H)
print('ok', total, 'projetos,', len(os.listdir(IMG)), 'imagens')
