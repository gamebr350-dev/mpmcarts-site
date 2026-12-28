#!/usr/bin/env python3
"""Gera o site v8 (MPMC ARTS 2.0, multipáginas com 3D interativo).
Páginas: /, /artes-e-posts/, /agente-ia/, /sites/, /aplicativos/, /servicos/ (Mais Serviços), /portfolio/, /sobre/, /contato/.
Uso: python3 tools/site8.py   (na raiz do repositório)"""
import re
import html, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from apps_markup import APPS, phone  # noqa: E402
import site7  # noqa: E402  (reaproveita dados do portfólio, diálogo e demo de apps)
from site7 import CSP, SITE, WA, wa, works_data, dialog, appdemo_html  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), '..')
e = html.escape

# ---------- Serviços e mensagens de contato ----------
SERV = {
    'artes': ('Artes e posts', 'Olá! Quero melhorar as artes e os posts da minha empresa.'),
    'ia': ('Agente de IA', 'Olá! Quero um agente de IA para automatizar o atendimento da minha empresa.'),
    'sites': ('Criação de site', 'Olá! Quero criar um site profissional para a minha empresa.'),
    'apps': ('Aplicativo', 'Olá! Quero conversar sobre um aplicativo para a minha empresa.'),
    'identidade': ('Identidade visual e logotipo', 'Olá! Quero criar ou renovar a identidade visual da minha empresa.'),
    'motion': ('Motion e vídeo', 'Olá! Quero um vídeo animado para divulgar a minha empresa.'),
    'mais': ('Outros serviços', 'Olá! Quero saber mais sobre os outros serviços da MPMC ARTS.'),
}
MAIN = [('/artes-e-posts/', 'Artes e Posts', 'Posts, stories e campanhas'), ('/agente-ia/', 'Agentes de IA', 'Atendimento automático no WhatsApp'),
        ('/sites/', 'Criação de Sites', 'Sites, landing pages e cardápios'), ('/aplicativos/', 'Aplicativos', 'Apps para pedidos e agendamentos')]
MORE = [('/servicos/', 'Mais Serviços'), ('/sobre/', 'Sobre'), ('/contato/', 'Contato')]


def cta(key, label, place, cls='btn'):
    return f'<a class="{cls}" href="/contato/?servico={key}" data-track="cta" data-service="{key}" data-place="{place}">{e(label)}</a>'


def ver(path):
    """Acrescenta ?v=<hash do conteúdo> para o navegador baixar a versão nova quando o arquivo muda."""
    import hashlib
    full = os.path.join(ROOT, path.lstrip('/'))
    try:
        return path + '?v=' + hashlib.sha1(open(full, 'rb').read()).hexdigest()[:8]
    except OSError:
        return path


def head(title, desc, path, ld, css=(), preload=None, robots='index,follow'):
    pre = f'<link rel="preload" href="{preload}" as="image" fetchpriority="high">\n' if preload else ''
    links = ''.join(f'<link rel="stylesheet" href="{ver(c)}">\n' for c in ('/css/v7.css', '/css/v8.css') + tuple(css))
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta name="robots" content="{robots}">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="MPMC ARTS">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0A0A0A">
<link rel="icon" href="/img/favicon.png">
<link rel="apple-touch-icon" href="/img/logo.png">
<link rel="preload" href="/fonts/montserrat-latin.woff2" as="font" type="font/woff2" crossorigin>
{pre}{links}<script src="{ver('/js/v7.js')}" defer></script>
<script src="{ver('/js/v8.js')}" defer></script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
'''


def nav(cur):
    def cu(h):
        return ' aria-current="page"' if h == cur else ''
    main = ''.join(f'<li><a href="{h}"{cu(h)}>{t}</a></li>' for h, t, _ in MAIN)
    more_cur = any(h == cur for h, _ in MORE)
    more = ''.join(f'<li><a href="{h}"{cu(h)}>{t}</a></li>' for h, t in MORE)
    mm_main = ''.join(f'<li><a href="{h}"{cu(h)}><b>{t}</b><span>{s}</span></a></li>' for h, t, s in MAIN)
    mm_more = ''.join(f'<li><a href="{h}"{cu(h)}>{t}</a></li>' for h, t in [('/portfolio/', 'Portfólio')] + MORE)
    return f'''<header class="nav nav8" data-nav8>
  <div class="container nav__in">
    <a class="brand" href="/" aria-label="MPMC ARTS, página inicial"><img src="/img/logo.png" alt="" width="40" height="35"><span>MPMC ARTS</span></a>
    <nav class="nav8__desk" aria-label="Principal"><ul class="nav8__main">{main}<li><a href="/portfolio/"{cu('/portfolio/')}>Portfólio</a></li>
      <li class="nav8__more"><button type="button" aria-expanded="false" aria-controls="mais-menu" data-more{' aria-current="true"' if more_cur else ''}>Mais<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5"/></svg></button><ul id="mais-menu" class="nav8__drop" hidden>{more}</ul></li></ul></nav>
    <a class="btn btn--sm nav8__cta" href="/contato/" data-track="cta" data-place="nav">Pedir orçamento</a>
    <button class="nav8__burger" type="button" aria-expanded="false" aria-controls="mmenu" data-mmenu><span></span><span class="sr">Abrir menu</span></button>
  </div>
  <div class="mmenu" id="mmenu" hidden>
    <nav aria-label="Menu do celular"><p class="mmenu__h">Serviços</p><ul class="mmenu__main">{mm_main}</ul><ul class="mmenu__more">{mm_more}</ul></nav>
    <a class="btn mmenu__wa" href="{wa('Olá, vim pelo site da MPMC ARTS.')}" target="_blank" rel="noopener" data-track="whatsapp" data-place="menu">Falar no WhatsApp</a>
  </div>
</header>
'''


WA_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.3-.4.8-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.1 5.1 0 0 0 1.1 2.7 11.7 11.7 0 0 0 4.5 4c1.7.7 2.3.8 3.2.7.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>'


def footer():
    serv = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t, _ in MAIN) + '<li><a href="/servicos/">Mais Serviços</a></li>'
    return f'''<footer class="foot">
  <div class="container">
    <div class="foot__mast"><img src="/img/logo.png" alt="" width="64" height="56"><div><b>MPMC ARTS</b><span>Design que vende. Passos, Minas Gerais, com atendimento online para todo o Brasil.</span></div></div>
    <div class="foot__cols">
      <div><h2>Serviços</h2><ul>{serv}</ul></div>
      <div><h2>Estúdio</h2><ul><li><a href="/portfolio/">Portfólio</a></li><li><a href="/sobre/">Sobre a MPMC</a></li><li><a href="/contato/">Pedir orçamento</a></li></ul></div>
      <div><h2>Contato</h2><ul><li><a href="{wa('Olá, vim pelo site da MPMC ARTS.')}" target="_blank" rel="noopener" data-track="whatsapp" data-place="rodape">WhatsApp <span class="nw">(35) 9 9868-5089</span></a></li><li><a href="https://www.instagram.com/mpmc.arts/" target="_blank" rel="noopener">Instagram <span class="nw">@mpmc.arts</span></a></li><li><span>Passos, MG</span></li></ul></div>
      <div><h2>Informações</h2><ul><li><a href="/privacidade/">Privacidade</a></li><li><a href="/portfolio/#creditos">Créditos de imagens</a></li></ul></div>
    </div>
    <div class="foot__base"><span>© 2026 MPMC ARTS. Passos, MG.</span><span>Projetos marcados como conceituais usam marcas fictícias criadas pelo estúdio.</span></div>
  </div>
</footer>
<a class="wa-float" href="{wa('Olá, vim pelo site da MPMC ARTS.')}" target="_blank" rel="noopener" aria-label="Conversar no WhatsApp" data-track="whatsapp" data-place="flutuante">{WA_ICON}</a>
</body>
</html>
'''


def write(path, html_):
    full = os.path.join(ROOT, path.strip('/'), 'index.html') if path != '/' else os.path.join(ROOT, 'index.html')
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w').write(html_)


def crumbs(name):
    return f'<p class="crumbs"><a href="/">Início</a> / {e(name)}</p>'


def bc_ld(name, path):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": f"{SITE}/"},
                                                          {"@type": "ListItem", "position": 2, "name": name, "item": f"{SITE}{path}"}]}


def service_ld(name, stype, path, offers=None):
    d = {"@type": "Service", "name": name, "serviceType": stype, "url": f"{SITE}{path}",
         "provider": {"@type": "ProfessionalService", "@id": f"{SITE}/#empresa", "name": "MPMC ARTS"},
         "areaServed": [{"@type": "City", "name": "Passos"}, {"@type": "State", "name": "Minas Gerais"}, {"@type": "Country", "name": "Brasil"}]}
    if offers:
        d["offers"] = offers
    return d


def faq_html(items, title='Perguntas frequentes.', hid='faq-t'):
    qs = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in items)
    return f'<section class="section section--deep" aria-labelledby="{hid}"><div class="container faq"><h2 id="{hid}">{e(title)}</h2><div>{qs}</div></div></section>'


def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def steps_html(items):
    return '<ol class="steps steps--row">' + ''.join(f'<li><span><b>{e(a)}</b><span>{e(b)}</span></span></li>' for a, b in items) + '</ol>'


def end_band(title, text, key, label, place):
    return f'''<section class="section" aria-labelledby="end-{place}"><div class="container"><div class="endband">
  <div><h2 id="end-{place}">{e(title)}</h2><p>{e(text)}</p></div>
  <div class="endband__acts">{cta(key, label, place)}<a class="link" href="{wa(SERV[key][1])}" target="_blank" rel="noopener" data-track="whatsapp" data-service="{key}" data-place="{place}-direto">Ou chame direto no WhatsApp</a></div>
</div></div></section>'''


# ---------- Componentes 3D e demonstrações ----------
CAMPAIGNS = [
    ('raiz', 'Açaiteria', 'Raiz Açaí', 'Foto do produto em destaque, preço legível e um só pedido: chamar no WhatsApp.'),
    ('brasa', 'Lanchonete', 'Brasa 77', 'Título que dá fome, combo explicado em uma linha e dia da promoção fixo.'),
    ('navalha', 'Barbearia', 'Navalha Norte', 'Clima da barbearia, serviço com preço e hora marcada como chamada.'),
    ('vertice', 'Loja de roupas', 'Vértice', 'Coleção com nome próprio, cor da estação e chamada para a vitrine.'),
]


def poster_src(k, size='800'):
    return f'/img/v8/poster-{k}-480.webp' if size == '480' else (f'/img/pf/poster-{k}-800.webp')


def stack_html(label='Pilha de artes conceituais'):
    cards = ''.join(f'<span class="stack__card" data-i="{i}"><img src="{poster_src(k, "480")}" alt="Arte conceitual {e(n)} ({e(seg.lower())})" width="480" height="600" {"fetchpriority=\"high\" " if i == 0 else ""}loading="{"eager" if i < 2 else "lazy"}" decoding="async"></span>'
                    for i, (k, seg, n, _) in enumerate(CAMPAIGNS))
    return f'''<figure class="stack3d">
      <button type="button" class="stack" data-stack data-tilt aria-pressed="false" aria-label="{e(label)}: separar e juntar as artes">{cards}</button>
      <figcaption>Artes conceituais com marcas fictícias. <span class="hint-mouse">Passe o mouse e clique para separar.</span><span class="hint-touch">Arraste para girar e toque para separar.</span></figcaption>
    </figure>'''


def compare_html(idp='cmp'):
    tabs = ''.join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-cmp-pick="{k}" data-after="{poster_src(k)}" data-before="/img/v8/antes-{k}-800.webp" data-why="{e(w)}" data-name="{e(n)}">{e(seg)}</button>'
                   for i, (k, seg, n, w) in enumerate(CAMPAIGNS))
    k, seg, n, w = CAMPAIGNS[0]
    return f'''<div class="cmpwrap" data-cmpwrap>
      <div class="seg cmp__tabs" role="group" aria-label="Escolha o segmento">{tabs}</div>
      <div class="cmp" data-cmp>
        <img class="cmp__after" src="{poster_src(k)}" alt="Depois: arte profissional da marca fictícia {e(n)}" width="800" height="1000" loading="lazy" decoding="async" data-cmp-after>
        <img class="cmp__before" src="/img/v8/antes-{k}-800.webp" alt="Antes: arte amadora para o mesmo negócio" width="800" height="1000" loading="lazy" decoding="async" data-cmp-before>
        <span class="cmp__line" aria-hidden="true"><i></i></span>
        <span class="cmp__tag cmp__tag--a">Antes</span><span class="cmp__tag cmp__tag--b">Depois</span>
        <label class="sr" for="{idp}-r">Comparar antes e depois</label>
        <input id="{idp}-r" class="cmp__range" type="range" min="0" max="100" value="50" data-cmp-range>
      </div>
      <p class="cmp__why"><b data-cmp-name>{e(n)}:</b> <span data-cmp-why>{e(w)}</span></p>
      <p class="small">Arraste a linha para comparar. As duas artes são exemplos criados pela MPMC com marcas fictícias.</p>
    </div>'''


def laptop_html():
    lays = [('odonto', 'Clínica', 'Odonto Clara: landing page com agendamento'), ('brasa', 'Cardápio', 'Brasa 77: cardápio digital com pedido no WhatsApp'), ('vertice', 'Loja', 'Vértice: catálogo de coleção')]
    btns = ''.join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-lay="{k}" data-src="/img/v8/lay-{k}.webp" data-alt="{e(a)}">{e(n)}</button>' for i, (k, n, a) in enumerate(lays))
    return f'''<figure class="laptop3d" data-laptopwrap>
      <div class="laptop" data-tilt data-swipe>
        <div class="laptop__lid"><div class="laptop__screen"><img src="/img/v8/lay-odonto.webp" alt="{e(lays[0][2])}" width="960" height="600" data-lay-img fetchpriority="high"></div></div>
        <div class="laptop__base"></div>
      </div>
      <div class="seg laptop__tabs" role="group" aria-label="Trocar o layout">{btns}</div>
      <figcaption>Layouts conceituais com marcas fictícias. <span class="hint-touch">Deslize sobre a tela para trocar.</span></figcaption>
    </figure>'''


def phone3d_html(app=None, label='Smartphone 3D com o aplicativo conceitual'):
    app = app or APPS[0]
    ph = phone(app, '/img/apps', '1', label=f'Telas do aplicativo conceitual {app["name"]}').replace('loading="lazy"', 'loading="eager"')
    names = ''.join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-p3d-go="{i + 1}">{e(s)}</button>' for i, s in enumerate(app['screens']))
    return f'''<figure class="p3dwrap" data-p3dwrap>
      <div class="p3d" data-p3d role="group" aria-label="{e(label)} {e(app['name'])}">
        <div class="p3d__body" data-p3d-body>
          <div class="p3d__face p3d__front">{ph}</div>
          <div class="p3d__face p3d__back" aria-hidden="true"><span class="p3d__cam"><i></i><i></i><i></i></span><span class="p3d__logo">{e(app['name'])}</span></div>
          <span class="p3d__side p3d__side--l" aria-hidden="true"></span><span class="p3d__side p3d__side--r" aria-hidden="true"></span>
          <span class="p3d__side p3d__side--t" aria-hidden="true"></span><span class="p3d__side p3d__side--b" aria-hidden="true"></span>
        </div>
      </div>
      <div class="p3d__ctrl"><div class="seg" role="group" aria-label="Telas do aplicativo">{names}</div>
        <div class="p3d__turn"><button type="button" class="btn btn--ghost btn--sm" data-p3d-turn="-1" aria-label="Girar para a esquerda">↺</button><button type="button" class="btn btn--ghost btn--sm" data-p3d-turn="1" aria-label="Girar para a direita">↻</button></div></div>
      <figcaption>{e(app['name'])} ({e(app['seg'].lower())}): protótipo conceitual, marca fictícia. <span class="hint-mouse">Arraste para girar e clique na tela para navegar.</span><span class="hint-touch">Arraste para girar e toque na tela para navegar.</span></figcaption>
    </figure>'''


WA_CHAT = [  # conversa fictícia: cliente (out, verde) e agente de IA da Raiz Açaí (in)
    ('out', 'Oi! Vocês entregam no Centro?', '19:02'),
    ('in', 'Oi! Entregamos sim, em até 40 minutos. Quer ver o cardápio?', '19:02'),
    ('out', 'Quero um açaí de 500 ml com banana e granola', '19:03'),
    ('in', 'Anotado: açaí 500 ml com banana e granola, R$ 19,90. Entrega ou retirada?', '19:03'),
    ('out', 'Entrega, por favor', '19:04'),
    ('in', 'Pedido confirmado! Chega em cerca de 35 minutos. Pix ou pagamento na entrega?', '19:04'),
]


def waphone_html():
    tick = '<i aria-hidden="true">✓✓</i>'
    msgs = ''.join(f'<p class="wa__m wa__m--{w}"><span>{e(t)}</span><small>{h}{tick if w == "out" else ""}</small></p>' for w, t, h in WA_CHAT)
    return f'''<figure class="p3dwrap p3dwrap--wa" data-p3dwrap>
      <div class="p3d" data-p3d role="img" aria-label="Smartphone 3D com uma conversa fictícia no WhatsApp: um cliente pede açaí e o agente de IA da Raiz Açaí, marca fictícia, responde e confirma o pedido">
        <div class="p3d__body" data-p3d-body>
          <div class="p3d__face p3d__front"><div class="wa" data-wa aria-hidden="true">
            <div class="wa__status"><b>19:04</b><span class="wa__sig"><i></i><i></i><i></i></span></div>
            <div class="wa__top"><span class="wa__back">‹</span><span class="wa__av">RA</span><div class="wa__who"><b>Raiz Açaí</b><small>online</small></div><span class="wa__ico">⋮</span></div>
            <div class="wa__log"><p class="wa__day">HOJE</p>{msgs}<p class="wa__m wa__m--in wa__typing"><span><i></i><i></i><i></i></span></p></div>
            <div class="wa__bar"><span class="wa__in">Mensagem</span><span class="wa__mic"></span></div>
          </div></div>
          <div class="p3d__face p3d__back" aria-hidden="true"><span class="p3d__cam"><i></i><i></i><i></i></span><span class="p3d__logo">MPMC ARTS</span></div>
          <span class="p3d__side p3d__side--l" aria-hidden="true"></span><span class="p3d__side p3d__side--r" aria-hidden="true"></span>
          <span class="p3d__side p3d__side--t" aria-hidden="true"></span><span class="p3d__side p3d__side--b" aria-hidden="true"></span>
        </div>
      </div>
      <div class="p3d__ctrl"><div class="p3d__turn"><button type="button" class="btn btn--ghost btn--sm" data-p3d-turn="-1" aria-label="Girar para a esquerda">↺</button><button type="button" class="btn btn--ghost btn--sm" data-p3d-turn="1" aria-label="Girar para a direita">↻</button></div></div>
      <figcaption>Conversa fictícia de demonstração com a Raiz Açaí, marca fictícia. <span class="hint-mouse">Arraste para girar.</span><span class="hint-touch">Arraste para o lado para girar.</span></figcaption>
    </figure>'''


BOT_NAME = 'Navalha Norte'


def chatdemo_html():
    chips = [('horario', 'Que horas vocês abrem?'), ('precos', 'Quanto custa o corte?'), ('agendar', 'Quero agendar'), ('local', 'Onde fica?')]
    cb = ''.join(f'<button type="button" data-bot-ask="{k}">{e(t)}</button>' for k, t in chips)
    return f'''<figure class="botwrap" id="demo">
      <div class="bot" data-bot data-tilt>
        <div class="bot__top"><span class="bot__av" aria-hidden="true">NN</span><div><b>{BOT_NAME}</b><small>Atendente virtual · demonstração</small></div></div>
        <div class="bot__log" data-bot-log role="log" aria-live="polite" aria-label="Conversa de demonstração">
          <p class="msg msg--in">Olá! Sou a atendente virtual da {BOT_NAME}, uma barbearia fictícia. Posso te ajudar com horários, preços e agendamento.</p>
        </div>
        <div class="bot__chips" data-bot-chips>{cb}</div>
        <form class="bot__form" data-bot-form><label class="sr" for="bot-in">Escreva uma pergunta</label><input id="bot-in" maxlength="120" autocomplete="off" placeholder="Escreva uma pergunta"><button type="submit" class="btn btn--sm">Enviar</button></form>
      </div>
      <figcaption><b>Demonstração.</b> Conversa simulada com respostas prontas de uma empresa fictícia. Não é atendimento real e nada sai deste site.</figcaption>
    </figure>'''


def motion_ad_html():
    return '''<div class="mad" data-mad role="img" aria-label="Anúncio animado conceitual da açaiteria fictícia Raiz Açaí: o pote aparece, o título Cremoso de verdade entra, o preço de 19,90 e o botão Peça no WhatsApp surgem">
        <div class="mad__bg"><img src="/img/v8/poster-raiz-480.webp" alt="" width="480" height="600" loading="lazy" decoding="async"></div>
        <span class="mad__ring" aria-hidden="true"></span>
        <p class="mad__t" aria-hidden="true">Cremoso<br><em>de verdade.</em></p>
        <p class="mad__p" aria-hidden="true"><small>Promo de terça</small>R$ 19,90</p>
        <p class="mad__b" aria-hidden="true">Peça no WhatsApp</p>
      </div>
      <button type="button" class="btn btn--ghost btn--sm mad__toggle" data-mad-toggle aria-pressed="false">Pausar animação</button>'''


# ---------- Páginas ----------
EMPRESA_LD = {"@type": "ProfessionalService", "@id": f"{SITE}/#empresa", "name": "MPMC ARTS", "slogan": "Design que vende.",
              "url": f"{SITE}/", "logo": f"{SITE}/img/logo.png", "image": f"{SITE}/img/og.jpg",
              "description": "Estúdio de design e tecnologia em Passos, MG: artes e posts para redes sociais, agentes de IA, criação de sites e aplicativos para empresas de todo o Brasil.",
              "telephone": "+55-35-99868-5089", "priceRange": "A partir de R$ 150",
              "address": {"@type": "PostalAddress", "addressLocality": "Passos", "addressRegion": "MG", "addressCountry": "BR"},
              "areaServed": [{"@type": "City", "name": "Passos"}, {"@type": "State", "name": "Minas Gerais"}, {"@type": "Country", "name": "Brasil"}],
              "sameAs": ["https://www.instagram.com/mpmc.arts/"]}


def home(works_all):
    teaser = [w for w in works_all if w['id'] in ('artes', 'apps', 'kora')]
    cards = ''.join(work_card(w) for w in teaser)
    rows = [
        ('02', 'Agentes de IA', '/agente-ia/', 'ia', 'Seu atendimento não para quando você está ocupado.',
         'Um agente responde dúvidas, orienta e organiza pedidos no WhatsApp, conforme as regras da sua empresa.',
         ['Respostas a dúvidas frequentes', 'Agendamentos e pedidos organizados', 'Chama você quando precisa'], 'Quero um agente de IA', 'mini-chat'),
        ('03', 'Criação de Sites', '/sites/', 'sites', 'Sua empresa encontrada e levada a sério.',
         'Um site próprio mostra seus serviços, responde o básico e leva o cliente direto para a conversa.',
         ['Institucional, landing page ou cardápio', 'Feito para o celular', 'Preparado para o Google'], 'Quero meu site', 'mini-laptop'),
        ('04', 'Aplicativos', '/aplicativos/', 'apps', 'Pedidos e agendamentos no celular do cliente.',
         'Para negócios com rotina de pedidos, agenda ou catálogo. Avaliamos antes se um app é mesmo o melhor caminho.',
         ['Agendamentos e pedidos', 'Catálogo e área do cliente', 'Painel para a sua equipe'], 'Quero um aplicativo', 'mini-phone'),
    ]
    rh = ''
    for n, name, href, key, title, text, items, lab, mini in rows:
        lis = ''.join(f'<li>{e(x)}</li>' for x in items)
        if mini == 'mini-chat':
            media = waphone_html()
        elif mini == 'mini-laptop':
            media = '<div class="mini mini--laptop" data-tilt aria-hidden="true"><div class="laptop__lid"><div class="laptop__screen"><img src="/img/v8/lay-brasa.webp" alt="" width="960" height="600" loading="lazy" decoding="async"></div></div><div class="laptop__base"></div></div>'
        else:
            media = f'<div class="mini mini--phone" data-tilt aria-hidden="true">{phone(APPS[1], "/img/apps", "2").replace("role=\"group\" ", "")}</div>'
        rh += f'''<article class="svc">
        <div class="svc__txt"><span class="svc__n">{n}</span><h3><a href="{href}">{e(name)}</a></h3><p class="svc__title">{e(title)}</p><p>{e(text)}</p><ul class="svc__list">{lis}</ul>
          <div class="svc__acts">{cta(key, lab, 'home-' + key, 'btn btn--ghost')}<a class="link" href="{href}">{e({'ia': 'Testar a demonstração', 'sites': 'Ver os layouts', 'apps': 'Girar o smartphone 3D'}[key])}</a></div></div>
        {media}
      </article>'''
    ld = {"@context": "https://schema.org", "@graph": [EMPRESA_LD,
          {"@type": "WebSite", "@id": f"{SITE}/#site", "url": f"{SITE}/", "name": "MPMC ARTS", "inLanguage": "pt-BR", "publisher": {"@id": f"{SITE}/#empresa"}}]}
    benefits = ['Artes para Instagram', 'Posts e stories', 'Criativos para anúncios', 'Padronização visual', 'Campanhas promocionais', 'Divulgação de produtos e serviços']
    page = head('MPMC ARTS | Artes, posts, sites, apps e IA em Passos MG',
                'Artes e posts profissionais para empresas de Passos e de todo o Brasil. Também criamos agentes de IA para WhatsApp, sites e aplicativos.',
                '/', ld, ('/css/apps.css',), '/img/v8/poster-raiz-480.webp') + nav('/') + f'''<main id="conteudo">
<section class="hero hero8" aria-labelledby="hero-t">
  <div class="container hero8__grid">
    <div>
      <p class="hero__tag"><img src="/img/logo.png" alt="" width="26" height="23">Design que vende.</p>
      <h1 id="hero-t">Posts à altura do que você vende.</h1>
      <p class="lead">Artes, posts e campanhas para pequenas e médias empresas. E, quando o negócio pede mais, agentes de IA, sites e aplicativos.</p>
      <div class="hero__acts">{cta('artes', 'Quero melhorar minhas artes', 'hero')}<a class="btn btn--ghost" href="#servicos">Ver todos os serviços</a></div>
    </div>
    {stack_html()}
  </div>
</section>

<section class="section feature" id="artes" aria-labelledby="artes-t">
  <div class="container feature__grid">
    <div class="feature__txt">
      <p class="badge">Serviço em destaque</p>
      <span class="svc__n">01</span>
      <h2 id="artes-t">Do post comum ao post que vende.</h2>
      <p class="lead">Muitas empresas têm bons produtos, mas não conseguem mostrar esse valor nas redes. A MPMC transforma a sua comunicação visual em peças organizadas, profissionais e feitas para chamar atenção.</p>
      <ul class="ticks">{''.join(f'<li>{e(b)}</li>' for b in benefits)}</ul>
      <p class="feature__price"><b class="num">Pacotes a partir de R$ 150</b><span>5 posts prontos em até 48 horas.</span></p>
      <div class="hero__acts">{cta('artes', 'Quero melhorar minhas artes', 'home-artes')}<a class="link" href="/artes-e-posts/">Ver pacotes e exemplos</a></div>
    </div>
    {compare_html('cmp-home')}
  </div>
</section>

<section class="section section--deep" id="servicos" aria-labelledby="serv-t">
  <div class="container">
    <div class="sec-head"><h2 id="serv-t">E quando o negócio pede mais.</h2><p>Atendimento automático, site próprio e aplicativo. Cada um tem uma página com demonstração para você testar.</p></div>
    {rh}
    <p class="svc__more">Também fazemos identidade visual, motion, vídeos, 3D de produto e tratamento de imagens. <a class="link" href="/servicos/">Ver mais serviços</a></p>
  </div>
</section>

<section class="section" aria-labelledby="work-t">
  <div class="container">
    <div class="sec-head"><h2 id="work-t">Trabalho que dá para ver.</h2><p>Projetos conceituais com marcas fictícias, criados pelo estúdio para mostrar cada serviço.</p></div>
    <ul class="works works--3" data-works>{cards}</ul>
    <div class="works__more"><a class="btn btn--ghost" href="/portfolio/">Ver o portfólio completo</a></div>
  </div>
</section>

<section class="section section--deep" aria-labelledby="proc-t">
  <div class="container">
    <div class="sec-head"><h2 id="proc-t">Como funciona.</h2><p>Simples, pelo WhatsApp, com preço combinado antes de começar.</p></div>
    {steps_html([('Conversa', 'Você conta o que precisa.'), ('Proposta', 'Escopo, prazo e valor por escrito.'), ('Criação', 'Você vê as prévias e pede ajustes.'), ('Entrega', 'Tudo pronto, com suporte combinado.')])}
  </div>
</section>
{end_band('Vamos deixar sua empresa com cara de marca?', 'Comece pelas artes ou pelo serviço que fizer mais sentido agora. O orçamento é gratuito.', 'artes', 'Quero melhorar minhas artes', 'home-fim')}
</main>
{dialog()}
<script type="application/json" id="works-data">{works_data(teaser)}</script>
''' + footer()
    write('/', page)


def artes():
    faq = [('Em quanto tempo recebo as artes?', 'O pacote Básico fica pronto em até 48 horas. Pacotes maiores têm o prazo combinado na proposta.'),
           ('Vocês também escrevem as legendas?', 'Sim. Os pacotes trazem sugestões de texto e o Completo inclui legendas prontas.'),
           ('Preciso ter logo?', 'Não. Se a empresa ainda não tem uma marca, criamos a identidade antes ou junto com as artes.'),
           ('Como funciona o pagamento?', 'Você paga 50% no Pix para começar e o restante na entrega.'),
           ('Posso pedir ajustes?', 'Pode. Cada entrega inclui rodadas de ajuste antes da versão final.')]
    packs = [('Básico', 'Para começar a postar com padrão.', '150', 'pronto em até 48 horas', ['5 posts para o feed', 'Sua identidade aplicada', 'Arquivos prontos para postar'], 'Olá! Quero o pacote Básico de artes (R$ 150).', False),
             ('Pacote Natalino', 'Feed e stories com a mesma cara.', '250', 'o mais pedido', ['8 posts para o feed', '4 stories', 'Planejamento de postagem do mês'], 'Olá! Quero o Pacote Natalino (8 posts e 4 stories, R$ 250).', True),
             ('Completo', 'Para quem quer vídeo também.', '400', 'artes e vídeos curtos', ['8 posts e 4 stories', '2 vídeos curtos para Reels', 'Legendas e planejamento'], 'Olá! Quero o pacote Completo de artes (R$ 400).', False)]
    ph = ''
    for n, d, v, note, items, msg, hl in packs:
        lis = ''.join(f'<li>{e(x)}</li>' for x in items)
        ph += f'<div class="price{" price--hl" if hl else ""}"><h3>{e(n)}</h3><p>{e(d)}</p><p class="price__v num"><small>R$</small>{v}</p><p class="price__n">{e(note)}</p><ul>{lis}</ul><a class="btn{"" if hl else " btn--ghost"}" href="{wa(msg)}" target="_blank" rel="noopener" data-track="whatsapp" data-service="artes-{v}" data-place="artes-precos">Quero este pacote</a></div>'
    ld = {"@context": "https://schema.org", "@graph": [
        service_ld('Artes e posts para redes sociais', 'Design para redes sociais', '/artes-e-posts/',
                   [{"@type": "Offer", "name": n, "price": v, "priceCurrency": "BRL"} for n, _, v, *_ in packs]),
        bc_ld('Artes e Posts', '/artes-e-posts/'), faq_ld(faq)]}
    page = head('Artes e posts para Instagram | MPMC ARTS, Passos MG',
                'Posts, stories e campanhas com padrão profissional para empresas. Pacotes a partir de R$ 150, prontos em até 48 horas.',
                '/artes-e-posts/', ld, (), '/img/v8/poster-raiz-480.webp') + nav('/artes-e-posts/') + f'''<main id="conteudo">
<section class="page-hero" aria-labelledby="pg-t"><div class="container page-hero__grid">
  <div>{crumbs('Artes e Posts')}<p class="badge">Serviço em destaque</p>
    <h1 id="pg-t">Suas redes com cara de marca.</h1>
    <p class="lead">Bons produtos merecem posts à altura. Criamos artes, stories e campanhas com o mesmo padrão, prontas para chamar atenção e trazer conversa.</p>
    <div class="hero__acts">{cta('artes', 'Quero minhas artes', 'artes-hero')}<a class="btn btn--ghost" href="#exemplos">Ver o antes e depois</a></div></div>
  {stack_html()}
</div></section>

<section class="section" aria-labelledby="pr-t"><div class="container split">
  <div><h2 id="pr-t">O problema.</h2><p class="lead">Post feito às pressas faz a empresa parecer menor do que é.</p></div>
  <ul class="cards3">
    <li><b>Cada post de um jeito</b><span>Cores, letras e fotos mudam a cada semana e o cliente não reconhece a marca.</span></li>
    <li><b>Informação demais</b><span>Texto amontoado esconde o produto, o preço e o que fazer depois.</span></li>
    <li><b>Sem constância</b><span>Sem planejamento, o perfil fica parado justo quando o cliente procura.</span></li>
  </ul>
</div></section>

<section class="section section--deep" aria-labelledby="so-t"><div class="container split">
  <div><h2 id="so-t">Como a MPMC resolve.</h2><p class="lead">Um padrão visual para a sua empresa e um plano para postar.</p></div>
  {steps_html([('Padrão da marca', 'Cores, letras e estilo definidos uma vez e aplicados em tudo.'), ('Planejamento', 'O que postar em cada dia, conforme o seu calendário.'), ('Peças que vendem', 'Produto em destaque, texto curto e uma chamada clara.'), ('Formato certo', 'Feed, stories e anúncios no tamanho de cada lugar.')])}
</div></section>

<section class="section" id="exemplos" aria-labelledby="ex-t"><div class="container feature__grid">
  <div class="feature__txt"><h2 id="ex-t">A diferença em um arrastar.</h2><p class="lead">Mesmo negócio, mesma oferta. De um lado, a arte comum. Do outro, a arte pensada para vender.</p>
    <ul class="ticks">{''.join(f'<li>{e(b)}</li>' for b in ['Artes profissionais para Instagram', 'Posts e stories', 'Criativos para anúncios', 'Padronização visual', 'Campanhas promocionais', 'Divulgação de produtos e serviços'])}</ul></div>
  {compare_html('cmp-artes')}
</div></section>

<section class="section section--deep" aria-labelledby="pk-t"><div class="container">
  <div class="sec-head"><h2 id="pk-t">Uma campanha, todos os formatos.</h2><p>Exemplo prático: a promoção da Raiz Açaí (marca fictícia) em story, feed e banner de anúncio, com a mesma identidade.</p></div>
  <figure class="wide-fig"><img src="/img/v8/criativos.webp" srcset="/img/v8/criativos-800.webp 800w, /img/v8/criativos.webp 1600w" sizes="(max-width: 960px) 100vw, 1180px" alt="A mesma campanha da Raiz Açaí em três formatos: story vertical, post de feed e banner horizontal" width="1600" height="1000" loading="lazy" decoding="async"></figure>
</div></section>

<section class="section" id="pacotes" aria-labelledby="pc-t"><div class="container">
  <div class="sec-head"><h2 id="pc-t">Pacotes.</h2><p>Mesmo preço para Passos e para o resto do Brasil. 50% no Pix para começar e o restante na entrega.</p></div>
  <div class="prices">{ph}</div>
</div></section>

<section class="section section--deep" aria-labelledby="hw-t"><div class="container">
  <div class="sec-head"><h2 id="hw-t">Como contratar.</h2></div>
  {steps_html([('Escolha o pacote', 'Ou peça um sob medida.'), ('Conte sobre a empresa', 'Produtos, ofertas e o que quer destacar.'), ('Aprove as prévias', 'Ajustes antes da versão final.'), ('Receba e poste', 'Arquivos prontos e planejamento do mês.')])}
</div></section>
{faq_html(faq, 'Dúvidas sobre artes e posts.')}
{end_band('Pronto para ter posts à altura?', 'Conte o seu negócio e escolha o pacote. Respondemos em horário comercial.', 'artes', 'Quero melhorar minhas artes', 'artes-fim')}
</main>
''' + footer()
    write('/artes-e-posts/', page)


def agente():
    faq = [('O agente responde qualquer coisa?', 'Não. Ele responde o que a sua empresa definir: horários, preços, serviços, pedidos e agendamentos. O que sair disso vai para você.'),
           ('Funciona no meu WhatsApp?', 'Funciona com o WhatsApp da empresa. Na conversa inicial vemos qual integração serve para o seu caso.'),
           ('Quanto custa?', 'R$ 150 por mês, que cobrem servidor, sistema e uso da IA, mais a implantação. Chame no WhatsApp para saber do desconto especial na implantação.'),
           ('E se o cliente quiser falar com uma pessoa?', 'O agente avisa você e passa a conversa adiante, com o resumo do que o cliente pediu.'),
           ('Dá para mudar as respostas depois?', 'Dá. Preços, horários e regras mudam e o agente é atualizado com eles.')]
    ld = {"@context": "https://schema.org", "@graph": [
        service_ld('Agente de IA para WhatsApp', 'Automação de atendimento com inteligência artificial', '/agente-ia/',
                   [{"@type": "Offer", "name": "Mensalidade do agente de IA", "price": "150", "priceCurrency": "BRL"}]),
        bc_ld('Agentes de IA', '/agente-ia/'), faq_ld(faq)]}
    page = head('Agente de IA para WhatsApp | MPMC ARTS, Passos MG',
                'Agente de IA que responde clientes, organiza pedidos e agendamentos no WhatsApp. Teste a demonstração e veja os valores.',
                '/agente-ia/', ld) + nav('/agente-ia/') + f'''<main id="conteudo">
<section class="page-hero" aria-labelledby="pg-t"><div class="container page-hero__grid">
  <div>{crumbs('Agentes de IA')}
    <h1 id="pg-t">Atendimento que não para quando você para.</h1>
    <p class="lead">Um agente de IA responde dúvidas, orienta clientes e organiza pedidos e agendamentos no WhatsApp, conforme as regras da sua empresa.</p>
    <div class="hero__acts">{cta('ia', 'Quero automatizar meu atendimento', 'ia-hero')}<a class="btn btn--ghost" href="#demo">Testar a demonstração</a></div></div>
  {chatdemo_html()}
</div></section>

<section class="section" aria-labelledby="pr-t"><div class="container split">
  <div><h2 id="pr-t">O problema.</h2><p class="lead">Cliente que espera resposta vai para o concorrente.</p></div>
  <ul class="cards3">
    <li><b>Mensagem sem resposta</b><span>Enquanto você atende, corta ou entrega, o WhatsApp acumula.</span></li>
    <li><b>Mesmas perguntas</b><span>Horário, preço e endereço, dezenas de vezes por dia.</span></li>
    <li><b>Pedido perdido</b><span>Informação espalhada na conversa vira erro de agenda ou de pedido.</span></li>
  </ul>
</div></section>

<section class="section section--deep" aria-labelledby="so-t"><div class="container">
  <div class="sec-head"><h2 id="so-t">Como funciona.</h2><p>O agente segue o roteiro da sua empresa e chama você quando precisa.</p></div>
  {steps_html([('Cliente pergunta', 'A qualquer hora, no WhatsApp.'), ('Agente responde', 'Com as informações que você aprovou.'), ('Organiza o pedido', 'Agenda, anota e confirma os dados.'), ('Avisa você', 'Quando precisa de uma pessoa ou fecha um pedido.')])}
</div></section>

<section class="section" aria-labelledby="bn-t"><div class="container split">
  <div><h2 id="bn-t">O que muda no dia a dia.</h2></div>
  <ul class="ticks ticks--2">{''.join(f'<li>{e(b)}</li>' for b in ['Atendimento automático a qualquer hora', 'Respostas a dúvidas frequentes', 'Solicitações organizadas', 'Clientes qualificados antes de chegar a você', 'Integração com sistemas, quando possível', 'Menos tarefas repetitivas'])}</ul>
</div></section>

<section class="section section--deep" aria-labelledby="pc-t"><div class="container">
  <div class="pricebar">
    <div><h2 id="pc-t">Valores.</h2><p class="lead">Preço claro, sem surpresa no fim do mês.</p></div>
    <div class="pricebar__v"><p class="price__v num"><small>R$</small>150<small>/mês</small></p><p>Cobre servidor, sistema e uso da IA.</p></div>
    <div class="pricebar__v"><p class="pricebar__deal">Desconto especial na implantação</p><p>Chame agora no WhatsApp e pergunte.</p><a class="btn" href="{wa('Olá! Quero saber do desconto especial na implantação do agente de IA.')}" target="_blank" rel="noopener" data-track="whatsapp" data-service="ia" data-place="ia-preco">Chamar no WhatsApp</a></div>
  </div>
</div></section>

<section class="section" aria-labelledby="hw-t"><div class="container">
  <div class="sec-head"><h2 id="hw-t">Como contratar.</h2></div>
  {steps_html([('Conversa', 'Entendemos como você atende hoje.'), ('Roteiro', 'Definimos respostas, regras e limites.'), ('Teste', 'Você conversa com o agente antes de ligar.'), ('No ar', 'Acompanhamento e ajustes mensais.')])}
</div></section>
{faq_html(faq, 'Dúvidas sobre o agente de IA.')}
{end_band('Quer ver isso no seu WhatsApp?', 'Conte como é o seu atendimento hoje. Se o agente não fizer sentido para você, dizemos isso também.', 'ia', 'Quero automatizar meu atendimento', 'ia-fim')}
</main>
''' + footer()
    write('/agente-ia/', page)


def sites():
    faq = [('Quanto custa um site?', 'A manutenção custa R$ 59 por mês e o domínio .com.br R$ 40 por ano, a preço de custo. A criação tem desconto especial: chame no WhatsApp para saber.'),
           ('O que a manutenção cobre?', 'Hospedagem, certificado de segurança, backup e até 2 alterações por mês.'),
           ('Funciona bem no celular?', 'Sim. Todo site é desenhado primeiro para o celular, que é onde a maioria dos clientes chega.'),
           ('Vou aparecer no Google?', 'O site sai com a estrutura que o Google lê: títulos, descrições, mapa do site e dados da empresa. A posição na busca depende também da concorrência e do tempo.'),
           ('Em quanto tempo fica pronto?', 'Uma landing page sai mais rápido que um site com várias páginas. O prazo vem por escrito na proposta.')]
    ld = {"@context": "https://schema.org", "@graph": [
        service_ld('Criação de sites', 'Criação de sites e landing pages', '/sites/',
                   [{"@type": "Offer", "name": "Manutenção mensal do site", "price": "59", "priceCurrency": "BRL"}]),
        bc_ld('Criação de Sites', '/sites/'), faq_ld(faq)]}
    page = head('Criação de sites em Passos MG | MPMC ARTS',
                'Sites institucionais, landing pages, cardápios e catálogos digitais, rápidos no celular e prontos para o Google. Manutenção R$ 59 por mês.',
                '/sites/', ld, (), '/img/v8/lay-odonto.webp') + nav('/sites/') + f'''<main id="conteudo">
<section class="page-hero" aria-labelledby="pg-t"><div class="container page-hero__grid">
  <div>{crumbs('Criação de Sites')}
    <h1 id="pg-t">Sua empresa encontrada e levada a sério.</h1>
    <p class="lead">Um site próprio ajuda o cliente a conhecer seus serviços, achar as informações e chamar você sem complicação.</p>
    <div class="hero__acts">{cta('sites', 'Quero meu site profissional', 'sites-hero')}<a class="btn btn--ghost" href="/portfolio/odonto-clara/">Abrir um site de exemplo</a></div></div>
  {laptop_html()}
</div></section>

<section class="section" aria-labelledby="pr-t"><div class="container split">
  <div><h2 id="pr-t">O problema.</h2><p class="lead">Só o Instagram não basta para quem procura no Google.</p></div>
  <ul class="cards3">
    <li><b>Não aparece na busca</b><span>Quem pesquisa o seu serviço na cidade encontra o concorrente.</span></li>
    <li><b>Informação espalhada</b><span>Preço, endereço e horário perdidos entre posts e conversas.</span></li>
    <li><b>Pouca confiança</b><span>Sem endereço próprio na internet, a empresa parece improvisada.</span></li>
  </ul>
</div></section>

<section class="section section--deep" aria-labelledby="tp-t"><div class="container">
  <div class="sec-head"><h2 id="tp-t">O que fazemos.</h2><p>Escolhemos o formato pelo que o seu cliente precisa encontrar.</p></div>
  <ul class="tiles">{''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in [('Site institucional', 'Quem é a empresa, serviços e contato.'), ('Landing page', 'Uma página para uma oferta ou serviço.'), ('Site comercial', 'Produtos, condições e pedido.'), ('Página de agendamento', 'O cliente escolhe o horário.'), ('Cardápio e catálogo', 'Fotos, preços e pedido no WhatsApp.'), ('Pronto para o Google', 'Responsivo, rápido e com SEO básico.')])}</ul>
</div></section>

<section class="section" aria-labelledby="ex-t"><div class="container feature__grid">
  <div class="feature__txt"><h2 id="ex-t">Teste um site de verdade.</h2><p class="lead">A Odonto Clara é uma clínica fictícia com site completo: tratamentos, dúvidas e escolha de horário em três passos. Abra no celular e no computador.</p>
    <div class="hero__acts"><a class="btn" href="/portfolio/odonto-clara/">Abrir o site de demonstração</a></div></div>
  <figure class="wide-fig"><img src="/img/pf/site-odonto-800.webp" srcset="/img/pf/site-odonto-800.webp 800w, /img/pf/site-odonto.webp 1600w" sizes="(max-width: 960px) 100vw, 640px" alt="Site conceitual Odonto Clara no computador e no celular" width="1600" height="1000" loading="lazy" decoding="async"><figcaption>Projeto conceitual, marca fictícia.</figcaption></figure>
</div></section>

<section class="section section--deep" aria-labelledby="pc-t"><div class="container">
  <div class="pricebar">
    <div><h2 id="pc-t">Valores.</h2><p class="lead">Site tem mensalidade, e ela vem informada antes de fechar.</p></div>
    <div class="pricebar__v"><p class="price__v num"><small>R$</small>59<small>/mês</small></p><p>Hospedagem, segurança, backup e até 2 alterações por mês. Domínio .com.br: R$ 40 por ano.</p></div>
    <div class="pricebar__v"><p class="pricebar__deal">Desconto especial na criação</p><p>Chame agora no WhatsApp e pergunte.</p><a class="btn" href="{wa('Olá! Quero saber do desconto especial na criação do site.')}" target="_blank" rel="noopener" data-track="whatsapp" data-service="sites" data-place="sites-preco">Chamar no WhatsApp</a></div>
  </div>
</div></section>

<section class="section" aria-labelledby="hw-t"><div class="container">
  <div class="sec-head"><h2 id="hw-t">Como contratar.</h2></div>
  {steps_html([('Conversa', 'O que o cliente precisa achar no site.'), ('Proposta', 'Páginas, prazo e valores por escrito.'), ('Prévia', 'Você navega e pede ajustes.'), ('No ar', 'Domínio, publicação e manutenção.')])}
</div></section>
{faq_html(faq, 'Dúvidas sobre sites.')}
{end_band('Vamos colocar sua empresa no Google?', 'Conte o que você vende e para quem. A proposta sai por escrito, com todos os valores.', 'sites', 'Quero meu site profissional', 'sites-fim')}
</main>
''' + footer()
    write('/sites/', page)


def aplicativos():
    cases = [('Barbearia', ['Agendar com o barbeiro', 'Ver horários livres', 'Lembrete do horário']), ('Restaurante', ['Cardápio com fotos', 'Pedido e acompanhamento*', 'Cartão fidelidade']),
             ('Academia', ['Planos e matrícula', 'Agendar aulas', 'Área do aluno']), ('Loja de roupas', ['Catálogo por categoria', 'Favoritos e ofertas', 'Checkout*']),
             ('Prestador de serviços', ['Pedido de orçamento', 'Agenda', 'Histórico do cliente'])]
    ch = ''.join(f'<li><b>{e(n)}</b><span>{e(", ".join(i))}</span></li>' for n, i in cases)
    feats = [('Android e iOS', 'Na Google Play e, quando fizer parte do escopo, na App Store.'), ('Pedidos e encomendas', 'Com acompanhamento, quando integrado.'), ('Agendamentos', 'Horários, profissionais e lembretes.'),
             ('Catálogos', 'Produtos e serviços por categoria.'), ('Painel administrativo', 'Para a sua equipe cadastrar e acompanhar.'), ('Integrações', 'Com sistemas que a empresa já usa, quando permitem.')]
    fh = ''.join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in feats)
    play = [('Conta de desenvolvedor', 'Conta no Google Play Console com taxa única paga ao Google, verificação de nome e endereço legais, e-mail e telefone. Empresas também precisam do número D-U-N-S, gratuito.'),
            ('Pacote AAB e assinatura', 'Apps novos vão no formato Android App Bundle, com a Assinatura de apps do Google Play.'),
            ('Nível de API', 'Desde 31/08/2026, apps novos e atualizações precisam mirar o Android 16 (API 36) ou superior.'),
            ('Privacidade e Segurança dos dados', 'Política de privacidade publicada e formulário Data Safety preenchido.'),
            ('Classificação e permissões', 'Questionário de classificação e justificativa das permissões sensíveis.'),
            ('Testes', 'Contas pessoais criadas depois de 13/11/2023 precisam de teste fechado com 12 testadores por 14 dias seguidos.'),
            ('Revisão do Google', 'O prazo varia e a aprovação depende das políticas da loja.'),
            ('Atualizações', 'Correções e atualizações exigidas por novas versões do Android.')]
    ph = ''.join(f'<li><span><b>{e(a)}</b><span>{e(b)}</span></span></li>' for a, b in play)
    faq = [('Quanto custa um aplicativo?', 'Depende das funções. Primeiro entendemos o negócio, avaliamos o que é viável e só então enviamos escopo, prazo e valor por escrito.'),
           ('O app fica no meu nome?', 'O recomendado é publicar na conta de desenvolvedor da sua empresa. Ajudamos a criar e configurar a conta.'),
           ('Tem mensalidade?', 'Apps com servidor, banco de dados ou notificações têm custos mensais. Eles aparecem no orçamento antes de fechar.'),
           ('Vocês garantem a aprovação na loja?', 'Não. Quem aprova é o Google e a Apple. Preparamos o app para seguir as políticas e acompanhamos a revisão.'),
           ('Dá para começar com um site?', 'Dá. Muitas vezes um site com agendamento ou catálogo resolve no começo, e o app vem depois.')]
    ld = {"@context": "https://schema.org", "@graph": [service_ld('Desenvolvimento de aplicativos', 'Aplicativos Android e iOS para empresas', '/aplicativos/'),
                                                       bc_ld('Aplicativos', '/aplicativos/'), faq_ld(faq)]}
    page = head('Criação de aplicativos para empresas | MPMC ARTS, Passos MG',
                'Aplicativos para pedidos, agendamentos e catálogos. Teste os protótipos, veja o smartphone 3D e entenda a publicação na Google Play.',
                '/aplicativos/', ld, ('/css/apps.css',)) + nav('/aplicativos/') + f'''<main id="conteudo">
<section class="page-hero" aria-labelledby="pg-t"><div class="container page-hero__grid">
  <div>{crumbs('Aplicativos')}
    <h1 id="pg-t">Seu processo vira aplicativo.</h1>
    <p class="lead">Pedidos, agendamentos, catálogo e relacionamento com o cliente num app com a sua marca. Antes de começar, avaliamos se um app é mesmo o melhor caminho.</p>
    <div class="hero__acts">{cta('apps', 'Quero um aplicativo para minha empresa', 'apps-hero')}<a class="btn btn--ghost" href="#testar">Testar os protótipos</a></div></div>
  {phone3d_html()}
</div></section>

<section class="section section--deep" id="testar" aria-labelledby="t-t"><div class="container">
  <div class="sec-head"><h2 id="t-t">Três conceitos para testar.</h2><p>Protótipos de portfólio com marcas fictícias. Não são apps publicados nem sistemas completos.</p></div>
  {appdemo_html()}
</div></section>

<section class="section" aria-labelledby="c-t"><div class="container split">
  <div><h2 id="c-t">O que um app faz pelo seu negócio.</h2><p class="lead">Exemplos por segmento. *Depende de integração com o sistema da loja.</p></div>
  <ul class="tiles tiles--list">{ch}</ul>
</div></section>

<section class="section section--deep" aria-labelledby="f-t"><div class="container"><div class="sec-head"><h2 id="f-t">Recursos.</h2><p>Combinados conforme a necessidade e a viabilidade de cada projeto.</p></div><div class="feat">{fh}</div></div></section>

<section class="section" id="google-play" aria-labelledby="gp-t">
  <div class="container play">
    <div><h2 id="gp-t">Da criação à Google Play.</h2>
      <p class="lead play__lead">Ajudamos a preparar e enviar o app, conforme o escopo contratado. Estas são as exigências atuais do Google.</p>
      <ol class="play__steps">{ph}</ol>
      <p class="sources">Fontes oficiais: <a href="https://support.google.com/googleplay/android-developer/" target="_blank" rel="noopener">Central de Ajuda do Play Console</a> e <a href="https://developer.android.com/distribute/console" target="_blank" rel="noopener">Android Developers</a>. Conferido em dezembro de 2026.</p>
    </div>
    <aside class="play__aside">
      <figure class="hl-wrap"><div class="hl-fig" data-hairline="padlock" role="img" aria-label="Cadeado que se abre quando o ponteiro chega perto"></div><figcaption>Segurança dos dados vem antes da publicação.</figcaption></figure>
      <div class="notice"><b>O que não prometemos</b><ul><li>Aprovação garantida: quem aprova é o Google.</li><li>Selo ou parceria com o Google: não temos.</li><li>Apps publicados em nosso nome: hoje a MPMC não tem apps na loja.</li></ul></div>
    </aside>
  </div>
</section>

<section class="section section--deep" aria-labelledby="hw-t"><div class="container">
  <div class="sec-head"><h2 id="hw-t">Como contratar.</h2></div>
  {steps_html([('Conversa', 'Como funciona o seu atendimento.'), ('Avaliação', 'O que é viável e o que resolve melhor.'), ('Protótipo', 'Telas para você testar antes.'), ('Desenvolvimento', 'Com testes e apoio na publicação.')])}
</div></section>
{faq_html(faq, 'Dúvidas sobre aplicativos.')}
{end_band('Vamos ver se um app faz sentido?', 'Conte como funciona o seu atendimento. Se um site ou um agente de IA resolver melhor, dizemos isso também.', 'apps', 'Quero um aplicativo para minha empresa', 'apps-fim')}
</main>
''' + footer()
    write('/aplicativos/', page)


def mais():
    groups = [
        ('Marca', [
            ('identidade', 'Identidade visual e logotipo', 'Uma marca reconhecível em qualquer lugar: logo, cores, letras e aplicações.', 'Faz a empresa parecer maior e mais confiável desde o primeiro contato.',
             '<img src="/img/pf/nomade-1-800.webp" alt="Identidade visual da marca fictícia Nômade Café e Torra" width="800" height="500" loading="lazy" decoding="async">', 'Nômade Café & Torra, marca fictícia'),
            ('mais', 'Materiais gráficos', 'Cardápios, cartões, flyers e banners com o mesmo padrão das redes.', 'Impresso e digital falando a mesma língua.',
             '<img src="/img/ex/cardapio.webp" alt="Cardápio de exemplo criado pela MPMC" width="800" height="1000" loading="lazy" decoding="async">', 'Cardápio de exemplo, marca fictícia'),
        ]),
        ('Imagem', [
            ('mais', 'Tratamento e edição de imagens', 'Cor, luz e enquadramento corrigidos para o produto aparecer como é.', 'Foto boa vende antes do texto ser lido.',
             '<div class="cmp cmp--sq" data-cmp><img class="cmp__after" src="/img/v8/foto-depois-800.webp" alt="Depois: foto de café tratada" width="800" height="800" loading="lazy" decoding="async"><img class="cmp__before" src="/img/v8/foto-antes-800.webp" alt="Antes: foto escura e torta" width="800" height="800" loading="lazy" decoding="async"><span class="cmp__line" aria-hidden="true"><i></i></span><span class="cmp__tag cmp__tag--a">Antes</span><span class="cmp__tag cmp__tag--b">Depois</span><label class="sr" for="cmp-foto">Comparar foto antes e depois</label><input id="cmp-foto" class="cmp__range" type="range" min="0" max="100" value="50" data-cmp-range></div>', 'Foto de banco tratada pela MPMC (Unsplash)'),
            ('motion', '3D de produto', 'Packshots e giros 3D feitos no Blender, sem estúdio fotográfico.', 'Produto com acabamento de marca grande, em foto e em vídeo.',
             '<video src="/img/pf/kora-giro.mp4" poster="/img/pf/kora-1-800.webp" muted loop playsinline preload="none" controls aria-label="Giro 3D do pote de sérum KORA, marca fictícia"></video>', 'KORA Skin, marca fictícia'),
        ]),
        ('Vídeo', [
            ('motion', 'Motion design 2D e 3D', 'Informações e produtos em vídeos animados que prendem a atenção.', 'Explica e divulga a oferta em poucos segundos.',
             motion_ad_html(), 'Anúncio animado da Raiz Açaí, marca fictícia'),
            ('motion', 'Vídeos publicitários e edição', 'Cortes, ritmo e acabamento para Reels, stories e anúncios.', 'Vídeo no formato e no tempo de cada rede.',
             '<video src="/img/pf/nomade-motion.mp4" poster="/img/pf/nomade-motion-800.webp" muted loop playsinline preload="none" controls aria-label="Abertura animada da marca fictícia Nômade"></video>', 'Abertura Nômade, feita no After Effects'),
        ]),
        ('Anúncios', [
            ('artes', 'Criativos para anúncios', 'A mesma campanha adaptada para feed, stories e banners de anúncio.', 'Anúncio com cara de marca, em todos os tamanhos.',
             '<img src="/img/v8/criativos-800.webp" alt="Campanha Raiz Açaí em story, feed e banner" width="800" height="500" loading="lazy" decoding="async">', 'Raiz Açaí, marca fictícia'),
        ]),
    ]
    gh = ''
    for gname, items in groups:
        cards = ''
        for i, (key, name, arg, strong, media, cap) in enumerate(items):
            slug = name.split(' ')[0].lower()
            cards += f'''<article class="xsvc" id="{'motion' if 'Motion' in name else slug}">
          <figure class="xsvc__media{' xsvc__media--tilt' if '<img' in media and 'cmp' not in media else ''}"{' data-tilt' if '<img' in media and 'cmp' not in media else ''}>{media}<figcaption>{e(cap)}</figcaption></figure>
          <div class="xsvc__txt"><h3>{e(name)}</h3><p>{e(arg)}</p><p class="xsvc__pf"><b>Ponto forte:</b> {e(strong)}</p>
            <a class="link" href="/contato/?servico={key}&amp;item={slug}" data-track="cta" data-service="{key}" data-place="mais-{slug}">Pedir orçamento</a></div>
        </article>'''
        gh += f'<section class="xgroup" aria-labelledby="g-{gname.lower()}"><h2 id="g-{gname.lower()}" class="xgroup__h">{e(gname)}</h2><div class="xgroup__grid">{cards}</div></section>'
    ld = {"@context": "https://schema.org", "@graph": [bc_ld('Mais Serviços', '/servicos/'),
          {"@type": "ItemList", "name": "Mais serviços da MPMC ARTS", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n} for i, n in enumerate(
              ['Identidade visual e logotipo', 'Materiais gráficos', 'Tratamento e edição de imagens', '3D de produto', 'Motion design 2D e 3D', 'Vídeos publicitários e edição', 'Criativos para anúncios'])]}]}
    page = head('Mais serviços: identidade, motion, vídeo e 3D | MPMC ARTS',
                'Identidade visual, materiais gráficos, tratamento de imagens, 3D de produto, motion design, vídeos e criativos para anúncios.',
                '/servicos/', ld) + nav('/servicos/') + f'''<main id="conteudo">
<section class="page-hero page-hero--short" aria-labelledby="pg-t"><div class="container">
  {crumbs('Mais Serviços')}
  <h1 id="pg-t">Mais serviços para a sua marca.</h1>
  <p class="lead">Complementos para quem já tem o básico e quer ir além. Só listamos o que o estúdio já entrega, todos com valor sob orçamento.</p>
</div></section>
<div class="container xwrap">{gh}</div>
{end_band('Não achou o que procura?', 'Conte o que você precisa. Se não for algo que fazemos bem, dizemos com sinceridade.', 'mais', 'Quero conhecer outros serviços', 'mais-fim')}
</main>
''' + footer()
    write('/servicos/', page)


def portfolio(works):
    cards = ''.join(work_card(w) for w in works)
    cats = [('todos', 'Todos'), ('publicidade', 'Artes e publicidade'), ('identidade', 'Identidade visual'), ('sites', 'Sites'), ('apps', 'Aplicativos'),
            ('ia', 'Agentes de IA'), ('motion', 'Vídeos e motion'), ('3d', 'Projetos 3D')]
    cats = [c for c in cats if c[0] == 'todos' or any(w['f'] == c[0] for w in works)]
    fbtn = ''.join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-filter="{k}">{t}</button>' for i, (k, t) in enumerate(cats))
    ld = {"@context": "https://schema.org", "@graph": [{"@type": "CollectionPage", "name": "Portfólio MPMC ARTS", "url": f"{SITE}/portfolio/", "isPartOf": {"@id": f"{SITE}/#site"}}, bc_ld('Portfólio', '/portfolio/')]}
    credits = ('Fotografias usadas dentro das peças conceituais: Unsplash (licença Unsplash), lista completa em /portfolio/creditos.txt. '
               'Logos, layouts, telas e marcas fictícias: MPMC ARTS. Logo e fotos da Gelatto: Gelatto Açaí e Sorveteria.')
    page = head('Portfólio | MPMC ARTS: artes, identidade, sites, apps, IA, motion e 3D',
                'Projetos da MPMC ARTS em artes, identidade visual, sites, aplicativos, agentes de IA, motion e 3D. Demonstrações identificadas com marcas fictícias.',
                '/portfolio/', ld, ('/css/apps.css',)) + nav('/portfolio/') + f'''<main id="conteudo">
<section class="page-hero page-hero--short" aria-labelledby="pf-t"><div class="container">
  {crumbs('Portfólio')}
  <h1 id="pf-t">Portfólio.</h1>
  <p class="lead">Trabalho para cliente, peças reais da própria MPMC e demonstrações com marcas fictícias, criadas pelo estúdio para mostrar cada serviço. Cada projeto mostra o problema, a solução e o que dá para explorar.</p>
</div></section>
<section class="section section--tight" aria-label="Projetos"><div class="container">
  <div class="filters" role="group" aria-label="Filtrar por categoria">{fbtn}</div>
  <ul class="works works--pf" data-works>{cards}</ul>
  <p class="sources" id="creditos">{e(credits)}</p>
</div></section>
{end_band('Quer um projeto assim?', 'Conte o que você precisa e receba um orçamento sem compromisso.', 'artes', 'Pedir orçamento', 'portfolio-fim')}
</main>
{dialog()}
<script type="application/json" id="works-data">{works_data(works)}</script>
''' + footer()
    write('/portfolio/', page)


def sobre():
    ld = {"@context": "https://schema.org", "@graph": [EMPRESA_LD, bc_ld('Sobre a MPMC', '/sobre/'),
          {"@type": "AboutPage", "name": "Sobre a MPMC ARTS", "url": f"{SITE}/sobre/", "about": {"@id": f"{SITE}/#empresa"}}]}
    tools = ['Photoshop', 'Illustrator', 'Blender', 'After Effects', 'Premiere Pro', 'CapCut', 'Figma e código próprio para sites']
    page = head('Sobre a MPMC ARTS | Estúdio de design em Passos MG',
                'A MPMC ARTS é um estúdio de design e tecnologia de Passos, MG. Conheça quem faz, como trabalhamos e as ferramentas que usamos.',
                '/sobre/', ld) + nav('/sobre/') + f'''<main id="conteudo">
<section class="page-hero" aria-labelledby="pg-t"><div class="container page-hero__grid">
  <div>{crumbs('Sobre a MPMC')}
    <h1 id="pg-t">Um estúdio pequeno, perto de você.</h1>
    <p class="lead">A MPMC ARTS é o estúdio do designer Marcos, em Passos, Minas Gerais. Criamos artes, marcas, sites, aplicativos e agentes de IA para empresas daqui e de todo o Brasil, com atendimento online.</p>
    <p class="about__p">Quem cria é quem atende. No comercial, Marcos conta com a ajuda de um parceiro que conhece vendas de perto.</p></div>
  <figure class="about__fig" data-tilt><img src="/img/id-cover.webp" alt="Capa do manual de identidade visual da MPMC ARTS" width="1200" height="750" loading="eager" decoding="async"><figcaption>Identidade da própria MPMC ARTS. Peça real.</figcaption></figure>
</div></section>

<section class="section section--deep" aria-labelledby="how-t"><div class="container">
  <div class="sec-head"><h2 id="how-t">Como trabalhamos.</h2></div>
  <div class="pillars">
    <div><b>Atendimento direto</b><span>Você fala com quem cria, sem intermediário.</span></div>
    <div><b>Preço às claras</b><span>Valores e mensalidades informados antes de fechar.</span></div>
    <div><b>Marca consistente</b><span>Post, site, app e IA com a mesma identidade.</span></div>
    <div><b>Sinceridade</b><span>Se outro caminho resolve melhor, dizemos.</span></div>
  </div>
</div></section>

<section class="section" aria-labelledby="tl-t"><div class="container split">
  <div><h2 id="tl-t">Ferramentas do estúdio.</h2><p class="lead">Programas profissionais de design, 3D e vídeo, e código próprio para sites e demonstrações.</p></div>
  <ul class="chips">{''.join(f'<li>{e(t)}</li>' for t in tools)}</ul>
</div></section>

<section class="section section--deep" id="avaliacoes" aria-labelledby="rev-t"><div class="container">
  <div class="sec-head"><h2 id="rev-t">Avaliações de clientes.</h2><p>Só publicamos avaliações reais, com autorização de quem escreveu.</p></div>
  <ul class="reviews" id="reviews-list" hidden></ul>
  <div class="reviews__empty" id="reviews-empty"><div><h3>As primeiras avaliações aparecem aqui.</h3><p>Já trabalhou com a MPMC ARTS? Conte como foi pelo WhatsApp e, com a sua autorização, sua avaliação entra nesta seção.</p></div><a class="btn btn--ghost" href="{wa('Olá! Quero deixar uma avaliação sobre o trabalho da MPMC ARTS.')}" target="_blank" rel="noopener" data-track="whatsapp" data-place="avaliacoes">Enviar minha avaliação</a></div>
</div></section>
{end_band('Vamos conversar?', 'Conte o que a sua empresa precisa. O orçamento é gratuito.', 'artes', 'Falar com a MPMC', 'sobre-fim')}
</main>
''' + footer()
    write('/sobre/', page)


def contato():
    opts = ''.join(f'<option value="{k}">{e(v[0])}</option>' for k, v in SERV.items())
    msgs = json.dumps({k: v[1] for k, v in SERV.items()}, ensure_ascii=False)
    ld = {"@context": "https://schema.org", "@graph": [EMPRESA_LD, bc_ld('Contato', '/contato/'),
          {"@type": "ContactPage", "name": "Contato MPMC ARTS", "url": f"{SITE}/contato/"}]}
    page = head('Contato e orçamento | MPMC ARTS, Passos MG',
                'Peça um orçamento de artes, agente de IA, site ou aplicativo. Monte a mensagem, revise e envie pelo WhatsApp (35) 9 9868-5089.',
                '/contato/', ld) + nav('/contato/') + f'''<main id="conteudo">
<section class="page-hero page-hero--short" aria-labelledby="pg-t"><div class="container">
  {crumbs('Contato')}
  <h1 id="pg-t">Vamos conversar sobre o seu projeto.</h1>
  <p class="lead">Escolha o serviço, conte um pouco do seu negócio e revise a mensagem. O WhatsApp abre com ela pronta, e quem envia é você.</p>
</div></section>
<section class="section section--tight" aria-label="Formulário de orçamento"><div class="container contact">
  <form class="form contact__form" id="contact-form" novalidate data-msgs='{e(msgs)}'>
    <div class="field"><label for="c-svc">Serviço</label><select id="c-svc" name="servico" required><option value="">Escolha uma opção</option>{opts}</select></div>
    <div class="field"><label for="c-nome">Seu nome</label><input id="c-nome" name="nome" autocomplete="name" required></div>
    <div class="field"><label for="c-emp">Empresa <small>(opcional)</small></label><input id="c-emp" name="empresa" autocomplete="organization"></div>
    <div class="field"><label for="c-seg">Tipo de negócio <small>(opcional)</small></label><input id="c-seg" name="segmento" placeholder="Ex.: açaiteria, barbearia, loja"></div>
    <div class="field field--full"><label for="c-det">O que você precisa <small>(opcional)</small></label><textarea id="c-det" name="detalhes" maxlength="500" placeholder="Ex.: quero 8 posts por mês para divulgar as promoções."></textarea></div>
    <div class="field field--full preview"><label for="c-prev">Sua mensagem <small>(revise e edite antes de enviar)</small></label><textarea id="c-prev" name="previa" maxlength="1200" data-preview></textarea>
      <button type="button" class="link preview__reset" data-preview-reset hidden>Refazer a mensagem com os dados acima</button></div>
    <p class="form__err" id="c-err" role="alert" hidden></p>
    <div class="form__foot"><p>Nada é enviado automaticamente. O WhatsApp abre com a mensagem para você conferir e tocar em enviar. Veja a <a href="/privacidade/">privacidade</a>.</p><button class="btn" type="submit">Revisar no WhatsApp</button></div>
  </form>
  <aside class="contact__aside">
    <div><h2>Fale direto.</h2><p><a class="link" href="{wa('Olá, vim pelo site da MPMC ARTS.')}" target="_blank" rel="noopener" data-track="whatsapp" data-place="contato-direto">WhatsApp (35) 9 9868-5089</a></p><p><a class="link" href="https://www.instagram.com/mpmc.arts/" target="_blank" rel="noopener">Instagram @mpmc.arts</a></p></div>
    <ul><li><b>Resposta</b> em horário comercial.</li><li><b>Orçamento</b> gratuito e sem compromisso.</li><li><b>Atendimento</b> em Passos, MG, e online para todo o Brasil.</li></ul>
  </aside>
</div></section>
</main>
''' + footer()
    write('/contato/', page)


def work_card(w):
    cover, alt = w['imgs'][0]
    if cover.startswith('/'):
        w2 = dict(w); w2['imgs'] = [('__ABS__', alt)] + list(w['imgs'][1:])
        out = site7.work_card(w2)
        out = re.sub(r' srcset="[^"]*__ABS__[^"]*" sizes="[^"]*"', '', out)
        return out.replace('/img/pf/__ABS__-800.webp', cover)
    return site7.work_card(w)


def build_works():
    by = {w['id']: dict(w) for w in site7.WORKS}
    extra = []
    meta = os.path.join(ROOT, 'img', 'pf', 'extra.json')
    if os.path.exists(meta):
        extra = json.load(open(meta))
    by['artes'].update(name='Campanhas para quatro segmentos', line='Açaiteria, lanchonete, barbearia e loja, com o antes e depois.',
                       imgs=[('poster-raiz', 'Cartaz Raiz Açaí: cremoso de verdade')] + list(by['artes']['imgs']),
                       prob='Arte amadora esconde o produto e não diz o que o cliente deve fazer.',
                       sol='Uma direção de arte por segmento: produto em destaque, título curto, preço legível e uma chamada clara.', link=('/artes-e-posts/#exemplos', 'Ver o antes e depois'))
    by['mpmc']['f'] = 'identidade'
    criativos = dict(id='criativos', cat='Criativos para anúncios', f='publicidade', name='Raiz Açaí em três formatos', line='Story, feed e banner da mesma campanha.', badge='Projeto conceitual', size='',
                     imgs=[('/img/v8/criativos.webp', 'Campanha Raiz Açaí em story, feed e banner')], prob='Campanha que muda de cara em cada formato perde força.',
                     sol='Uma única direção aplicada em story, feed e banner de anúncio, cada um no tamanho certo.', link=('/servicos/#criativos', 'Ver em Mais Serviços'))
    layouts = dict(id='layouts', cat='Sites', f='sites', name='Cardápio e catálogo digitais', line='Brasa 77 e Vértice, para trocar no notebook 3D.', badge='Projeto conceitual', size='',
                   imgs=[('/img/v8/lay-brasa.webp', 'Cardápio digital da Brasa 77'), ('/img/v8/lay-vertice.webp', 'Catálogo da loja Vértice')],
                   prob='Cardápio em foto de papel e catálogo só no direct dificultam o pedido.', sol='Páginas leves, com categorias, preços e o pedido indo direto para o WhatsApp.', link=('/sites/', 'Ver na página de Sites'))
    ia = dict(id='ia-demo', cat='Agentes de IA', f='ia', name='Atendente virtual Navalha Norte', line='Conversa de demonstração para testar no site.', badge='Projeto conceitual', size='',
              imgs=[('/img/v8/ia-demo.webp', 'Conversa de demonstração com a atendente virtual da barbearia fictícia Navalha Norte')],
              prob='A barbearia perde horários porque não consegue responder enquanto atende.',
              sol='Um roteiro de atendimento que responde horários e preços, oferece horários livres e confirma o agendamento.', link=('/agente-ia/#demo', 'Testar a demonstração'))
    motion_acai = dict(id='raiz-motion', cat='Motion design', f='motion', name='Raiz Açaí: anúncio animado', line='Animação leve que roda direto na página.', badge='Projeto conceitual', size='',
                       imgs=[('poster-raiz', 'Quadro final do anúncio animado da Raiz Açaí')], prob='Anúncio parado passa batido no feed.',
                       sol='Animação curta: o produto entra, o título aparece e o preço e o botão fecham a peça.', link=('/servicos/#motion', 'Ver a animação'))
    order = ['artes', 'criativos', 'nomade', 'mpmc', 'odonto', 'layouts', 'apps', 'ia-demo']
    works = [by[k] if k in by else {'criativos': criativos, 'layouts': layouts, 'ia-demo': ia}[k] for k in order]
    for x in extra:
        x = dict(x); x['imgs'] = [tuple(i) for i in x['imgs']]
        if x.get('first'):
            works.insert(0, x)
        else:
            works.append(x)
        if x['id'] == 'nomade-motion':
            works.append(motion_acai)
    return works


PRIV_HTML = '<p class="upd">Atualizada em 15 de dezembro de 2026.</p>\n<p>Esta política explica como a MPMC ARTS, estúdio de design de Passos, MG, trata as informações de quem visita o site mpmcarts.com.br e entra em contato com a gente, de acordo com a Lei Geral de Proteção de Dados (Lei 13.709/2018).</p>\n\n<h2>Quais dados coletamos</h2>\n<p>O site não tem cadastro, login nem banco de dados. O formulário de orçamento não salva nada: ele só monta uma mensagem e abre a conversa no WhatsApp. Recebemos apenas o que você decide nos enviar por lá, como nome, nome do negócio, serviço de interesse e a descrição do que precisa.</p>\n\n<h2>Para que usamos</h2>\n<ul>\n<li>Responder o seu contato e preparar o orçamento.</li>\n<li>Executar o serviço contratado e combinar entregas e pagamentos.</li>\n<li>Publicar uma avaliação sua no site, somente com a sua autorização expressa.</li>\n</ul>\n\n<h2>Compartilhamento</h2>\n<p>Não vendemos nem compartilhamos seus dados para fins de marketing. As conversas acontecem no WhatsApp, que tem a própria política de privacidade. O site é hospedado no GitHub Pages e passa pela Cloudflare. As fontes ficam no próprio site. Esses serviços podem registrar dados técnicos de acesso, como endereço IP e navegador, para funcionar e se proteger.</p>\n\n<h2>Cookies</h2>\n<p>O site não usa cookies próprios de rastreamento ou publicidade. Para saber quantas pessoas visitam o site e quais botões são mais usados, usamos o Cloudflare Web Analytics, que conta visitas de forma agregada, sem cookies e sem identificar você.</p>\n\n<h2>Por quanto tempo guardamos</h2>\n<p>As conversas ficam no WhatsApp pelo tempo necessário para o atendimento e para cumprir obrigações legais. Você pode pedir a exclusão a qualquer momento.</p>\n\n<h2>Seus direitos</h2>\n<p>Você pode pedir para ver, corrigir ou apagar os dados que nos enviou, e retirar uma autorização dada antes, como a de publicar sua avaliação. Basta chamar no WhatsApp <a href="https://wa.me/5535998685089">(35) 9 9868-5089</a> ou no Instagram <a href="https://instagram.com/mpmc.arts">@mpmc.arts</a>.</p>\n\n<h2>Mudanças nesta política</h2>\n<p>Se esta política mudar, a nova versão fica publicada nesta página com a data de atualização.</p>'


def privacidade():
    ld = {"@context": "https://schema.org", "@graph": [EMPRESA_LD, bc_ld('Privacidade', '/privacidade/')]}
    page = head('Política de privacidade | MPMC ARTS',
                'Como a MPMC ARTS trata os dados de quem visita o site e entra em contato pelo WhatsApp, de acordo com a LGPD.',
                '/privacidade/', ld) + nav('/privacidade/') + f'''<main id="conteudo">
<section class="page-hero" aria-labelledby="pg-t"><div class="container">
  {crumbs('Privacidade')}
  <h1 id="pg-t">Política de privacidade.</h1>
</div></section>
<section class="section"><div class="container prose">
{PRIV_HTML}
</div></section>
</main>
''' + footer()
    write('/privacidade/', page)


if __name__ == '__main__':
    works = build_works()
    home(works); artes(); agente(); sites(); aplicativos(); mais(); portfolio(works); sobre(); contato(); privacidade()
    print('ok')
