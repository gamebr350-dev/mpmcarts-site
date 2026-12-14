#!/usr/bin/env python3
"""Gera o site v7 (Redesign 2.0): index.html, aplicativos/index.html e portfolio/index.html.
Uso: python3 tools/site7.py   (rodar na raiz do repositório)"""
import html, json, os, sys
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(__file__))
from apps_markup import APPS, phone  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), '..')
WA = '5535998685089'
e = html.escape
SITE = 'https://mpmcarts.com.br'


def wa(msg):
    return f'https://wa.me/{WA}?text={quote(msg)}'


CSP = ("default-src 'self'; script-src 'self' https://static.cloudflareinsights.com; style-src 'self'; font-src 'self'; "
       "img-src 'self' data:; media-src 'self'; connect-src 'self' https://cloudflareinsights.com; object-src 'none'; base-uri 'self'; "
       "form-action 'self'; frame-src 'none'; worker-src 'none'; manifest-src 'self'; upgrade-insecure-requests")

ICON = {
    'design': '<path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/>',
    'site': '<rect x="3" y="4.5" width="18" height="13" rx="2"/><path d="M8 21h8M12 17.5V21"/>',
    'app': '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
    'ia': '<path d="M12 3v3M12 18v3M3 12h3M18 12h3"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
}


def svg(name):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICON[name]}</svg>'


NAV = [('/#servicos', 'Serviços'), ('/aplicativos/', 'Aplicativos'), ('/portfolio/', 'Portfólio'), ('/#precos', 'Preços'), ('/#duvidas', 'Dúvidas')]


def head(title, desc, path, extra_ld=None, css_extra=(), preload_img=None):
    ld = extra_ld or {}
    pre = f'<link rel="preload" href="{preload_img}" as="image" fetchpriority="high">\n' if preload_img else ''
    css = ''.join(f'<link rel="stylesheet" href="{c}">\n' for c in ('/css/v7.css',) + tuple(css_extra))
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
<meta name="robots" content="index,follow">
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
{pre}{css}<script src="/js/v7.js" defer></script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
'''


def nav(current=''):
    links = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a></li>' for h, t in NAV)
    return f'''<header class="nav" data-nav>
  <div class="container nav__in">
    <a class="brand" href="/" aria-label="MPMC ARTS, página inicial"><img src="/img/logo.png" alt="" width="40" height="35"><span>MPMC ARTS</span></a>
    <nav aria-label="Principal"><ul class="nav__links" id="menu">{links}</ul></nav>
    <button class="btn btn--ghost btn--sm nav__menu" type="button" aria-expanded="false" aria-controls="menu" data-menu>Menu</button>
    <a class="btn btn--sm" href="/#orcamento" data-track="cta" data-place="nav">Pedir orçamento</a>
  </div>
</header>
'''


def footer():
    wa_icon = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.3-.4.8-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.1 5.1 0 0 0 1.1 2.7 11.7 11.7 0 0 0 4.5 4c1.7.7 2.3.8 3.2.7.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>'
    return f'''<footer class="foot">
  <div class="container">
    <div class="foot__mast"><img src="/img/logo.png" alt="" width="64" height="56"><div><b>MPMC ARTS</b><span>Design que vende. Passos, Minas Gerais, com atendimento online para todo o Brasil.</span></div></div>
    <div class="foot__cols">
      <div><h4>Serviços</h4><ul><li><a href="/servicos/">Design e identidade visual</a></li><li><a href="/sites/">Sites e landing pages</a></li><li><a href="/aplicativos/">Aplicativos mobile</a></li><li><a href="/agente-ia/">IA e automação</a></li></ul></div>
      <div><h4>Estúdio</h4><ul><li><a href="/portfolio/">Portfólio</a></li><li><a href="/#processo">Como trabalhamos</a></li><li><a href="/#precos">Preços</a></li><li><a href="/#duvidas">Dúvidas</a></li></ul></div>
      <div><h4>Contato</h4><ul><li><a href="{wa('Olá, vim pelo site da MPMC ARTS.')}" target="_blank" rel="noopener" data-track="whatsapp" data-place="rodape">WhatsApp (35) 9 9868-5089</a></li><li><a href="https://www.instagram.com/mpmc.arts/" target="_blank" rel="noopener">Instagram @mpmc.arts</a></li><li><a href="/#orcamento">Pedir orçamento</a></li></ul></div>
      <div><h4>Informações</h4><ul><li><a href="/privacidade/">Privacidade</a></li><li><a href="/portfolio/#creditos">Créditos de imagens</a></li></ul></div>
    </div>
    <div class="foot__base"><span>© 2026 MPMC ARTS. Passos, MG.</span><span>Projetos marcados como conceituais usam marcas fictícias criadas pelo estúdio.</span></div>
  </div>
</footer>
<a class="wa-float" href="{wa('Olá, vim pelo site da MPMC ARTS.')}" target="_blank" rel="noopener" aria-label="Conversar no WhatsApp" data-track="whatsapp" data-place="flutuante">{wa_icon}</a>
</body>
</html>
'''


# ---------- Conteúdo ----------
FRONTS = [
    dict(id='design', n='01  Design e identidade visual', title='Uma marca que parece grande desde o primeiro olhar.',
         lead='Logo, identidade e peças de divulgação com o mesmo padrão visual. O cliente reconhece sua empresa e confia antes de perguntar o preço.',
         items=['Logotipo', 'Identidade visual', 'Artes para redes sociais', 'Criativos para anúncios', 'Cardápios', 'Banners e materiais impressos', 'Apresentações', 'Tratamento de fotos de produto'],
         price='Pacotes de artes a partir de R$ 150', note='5 posts. Identidade visual com valor combinado no orçamento.',
         cta='Quero artes para minha empresa', msg='Olá! Quero um orçamento de design para a minha empresa.', more=('/servicos/', 'Ver serviços de design'),
         img='artes-parede', alt='Três cartazes publicitários conceituais da MPMC: hamburgueria, barbearia e loja de roupas', cap='Artes conceituais: Brasa 77, Navalha Norte e Vértice (marcas fictícias)'),
    dict(id='sites', n='02  Sites e presença digital', title='Um site que apresenta, explica e já chama para a conversa.',
         lead='Seu negócio organizado numa página rápida no celular, encontrada no Google e com o botão do WhatsApp sempre à vista.',
         items=['Site institucional', 'Landing page', 'Site com agendamento', 'Catálogo digital', 'Página de apresentação', 'SEO local'],
         price='Criação a partir de R$ 240', note='Para os 5 primeiros clientes. Manutenção R$ 59/mês e domínio R$ 40/ano.',
         cta='Quero um site profissional', msg='Olá! Quero criar um site profissional para a minha empresa.', more=('/sites/', 'Como funciona o site'),
         img='site-odonto', alt='Landing page conceitual da clínica fictícia Odonto Clara no computador e no celular', cap='Site conceitual: Odonto Clara (marca fictícia), aberto para testar'),
    dict(id='apps', n='03  Aplicativos mobile', title='Seu negócio pode ter um aplicativo próprio.',
         lead='Agendamento, pedidos, catálogo e fidelidade no celular do seu cliente, com a sua marca. Antes de começar, avaliamos o que é viável para o seu caso.',
         items=['Android', 'iOS', 'Multiplataforma', 'Agendamento', 'Pedidos', 'Fidelidade', 'Área do cliente', 'Painel administrativo', 'Notificações'],
         price='Sob orçamento', note='Escopo, prazo e valor definidos depois de uma conversa sobre o seu negócio.',
         cta='Quero um aplicativo', msg='Olá! Quero conversar sobre um aplicativo para o meu negócio.', more=('/aplicativos/', 'Ver os 3 apps conceituais'),
         img='app-navalha', alt='Três telas do aplicativo conceitual Navalha Norte, de barbearia', cap='App conceitual: Navalha Norte (marca fictícia)'),
    dict(id='ia', n='04  IA e automação', title='Atendimento que responde rápido, mesmo fora do horário.',
         lead='Um agente de IA no WhatsApp tira dúvidas, agenda e chama você quando precisa. Também usamos IA para melhorar fotos de produtos e de perfil.',
         items=['Agente de IA no WhatsApp', 'Assistente virtual', 'Automação de atendimento', 'Integração entre ferramentas', 'Melhoria de fotos', 'Soluções sob medida'],
         price='Implantação R$ 360 + R$ 150/mês', note='Para os 5 primeiros clientes. A mensalidade cobre servidor, sistema e uso da IA.',
         cta='Quero conhecer o agente de IA', msg='Olá! Quero conhecer as soluções de IA da MPMC ARTS.', more=('/agente-ia/', 'Como o agente funciona'),
         chat=True),
]

CHAT = [('in', 'Oi! Vocês abrem amanhã?', '22:47'), ('out', 'Oi! Abrimos amanhã das 9h às 19h. Quer que eu reserve um horário para você?', '22:47'),
        ('in', 'Quero sim, de manhã', '22:48'), ('out', 'Tenho às 9h30 e às 11h. Qual fica melhor?', '22:48')]

SEGS = [
    dict(id='barbearia', name='Barbearia e salão', title='Agenda cheia e cliente que volta.',
         text='Para quem vive de horário marcado: menos mensagem perdida, menos falta e mais retorno.',
         sol=[('Design', 'Identidade, tabela de serviços e posts para o Instagram'), ('Site', 'Página com serviços, fotos e botão para agendar'), ('Aplicativo', 'Agendamento com escolha de profissional e lembrete'), ('IA', 'Agente que responde preços e marca horário no WhatsApp')],
         img='/img/pf/poster-navalha-800.webp', alt='Arte conceitual da barbearia fictícia Navalha Norte', cap='Conceito: Navalha Norte'),
    dict(id='restaurante', name='Restaurante e lanchonete', title='Cardápio que dá fome e pedido sem confusão.',
         text='Fotos e cardápio bem feitos vendem antes do primeiro contato, e o pedido organizado evita erro.',
         sol=[('Design', 'Cardápio, artes de promoção e tratamento das fotos dos pratos'), ('Site', 'Cardápio digital com link para pedido'), ('Aplicativo', 'Pedidos, acompanhamento e cartão fidelidade (com integração)'), ('IA', 'Atendente que envia o cardápio e responde horários')],
         img='/img/pf/poster-brasa-800.webp', alt='Arte conceitual da hamburgueria fictícia Brasa 77', cap='Conceito: Brasa 77'),
    dict(id='loja', name='Loja e varejo', title='Vitrine aberta 24 horas no celular.',
         text='Mostre a coleção, destaque ofertas e mantenha o cliente por perto entre uma compra e outra.',
         sol=[('Design', 'Campanhas de coleção, fotos de produto e anúncios'), ('Site', 'Catálogo digital com categorias e WhatsApp'), ('Aplicativo', 'Vitrine, favoritos, cadastro e ofertas (checkout se houver integração)'), ('IA', 'Respostas sobre tamanhos, estoque e entrega')],
         img='/img/pf/poster-vertice-800.webp', alt='Arte conceitual da loja fictícia Vértice', cap='Conceito: Vértice'),
    dict(id='academia', name='Academia e estúdio', title='Aluno organizado e relação que dura.',
         text='Planos claros, aulas agendadas e comunicação direta ajudam a reduzir a desistência.',
         sol=[('Design', 'Identidade, artes de matrícula e de desafios'), ('Site', 'Página de planos com aula experimental'), ('Aplicativo', 'Cadastro, planos, agendamento de aulas, área do aluno e avisos'), ('IA', 'Atendimento sobre planos e horários das turmas')],
         fig='phone', cap='Aplicativo de academia: desenvolvido sob encomenda'),
    dict(id='servicos', name='Prestador de serviços', title='Orçamento organizado do primeiro contato à entrega.',
         text='Clínicas, oficinas, técnicos e consultórios: o cliente encontra, entende e pede orçamento sem atrito.',
         sol=[('Design', 'Identidade e materiais que passam confiança'), ('Site', 'Landing page com serviços e agendamento'), ('Aplicativo', 'Solicitação de orçamento, histórico e área do cliente'), ('IA', 'Triagem de pedidos e respostas às dúvidas frequentes')],
         img='/img/pf/site-odonto-800.webp', alt='Landing page conceitual da clínica fictícia Odonto Clara', cap='Conceito: Odonto Clara'),
]

# Portfólio: (id, categoria, filtro, nome, linha, badge, imagens, problema, solução, link)
WORKS = [
    dict(id='apps', cat='Aplicativos', f='apps', name='Três apps para negócios locais', line='Barbearia, lanchonete e loja, com telas navegáveis.', badge='Projeto conceitual', size='wide',
         imgs=[('app-navalha', 'Telas do app Navalha Norte'), ('app-brasa', 'Telas do app Brasa 77'), ('app-vertice', 'Telas do app Vértice')],
         prob='Negócios que dependem de agendamento, pedido ou vitrine perdem clientes no vai e vem de mensagens.',
         sol='Três aplicativos com identidade própria e 3 telas cada: boas-vindas, tela principal e a função que resolve o problema (agendar, pedir, comprar).',
         link=('/aplicativos/', 'Testar os protótipos')),
    dict(id='nomade', cat='Identidade visual', f='identidade', name='Nômade Café & Torra', line='Logo, paleta, tipografia e aplicações.', badge='Projeto conceitual', size='',
         imgs=[('nomade-1', 'Capa da identidade Nômade Café & Torra'), ('nomade-2', 'Variações da marca, paleta e tipografia'), ('nomade-3', 'Aplicações em embalagem, cartões e balcão')],
         prob='Uma torrefação pequena precisa parecer especial ao lado de marcas grandes na prateleira.',
         sol='Um símbolo que une o grão de café e a rota de viagem, paleta terrosa e tipografia serifada aplicados em embalagem, cartões e balcão.', link=None),
    dict(id='artes', cat='Artes publicitárias', f='publicidade', name='Campanhas para três segmentos', line='Hamburgueria, barbearia e loja de roupas.', badge='Projeto conceitual', size='half',
         imgs=[('artes-parede', 'Os três cartazes lado a lado'), ('poster-brasa', 'Cartaz Brasa 77: smash duplo'), ('poster-navalha', 'Cartaz Navalha Norte: hora marcada'), ('poster-vertice', 'Cartaz Vértice: coleção Sol 27')],
         prob='Post genérico não para o dedo de quem está rolando o feed.',
         sol='Uma direção de arte por segmento: título comercial forte, foto em destaque e chamada para a ação com a oferta clara.', link=None),
    dict(id='odonto', cat='Site', f='sites', name='Odonto Clara', line='Landing page com agendamento demonstrativo.', badge='Projeto conceitual', size='half',
         imgs=[('site-odonto', 'Landing page Odonto Clara no computador e no celular')],
         prob='Clínicas recebem a mesma pergunta o dia todo e perdem pacientes que querem marcar fora do horário.',
         sol='Uma página que explica os tratamentos, responde as dúvidas e leva para a escolha do horário em três passos.',
         link=('/portfolio/odonto-clara/', 'Abrir o site de demonstração')),
    dict(id='mpmc', cat='Identidade visual', f='estudio', name='Identidade da MPMC ARTS', line='A marca do próprio estúdio.', badge='Peça real', size='',
         imgs=[('../id-cover', 'Capa do manual de identidade da MPMC ARTS'), ('../id-applications', 'Aplicação da marca em papelaria'), ('../id-social', 'Aplicação no perfil de rede social')],
         prob='O estúdio precisava de uma marca própria à altura do que entrega.',
         sol='Logo, manual de marca e aplicações em papelaria, celular e mídia exterior.', link=None),
    dict(id='produto', cat='Anúncios de produto', f='estudio', name='Ring light e fone USB-C', line='Anúncios para venda online.', badge='Peça real', size='',
         imgs=[('../ring-1', 'Anúncio de ring light'), ('../ring-utilidade', 'Ring light em quatro situações de uso'), ('../fone-1', 'Anúncio de fone USB-C com ficha técnica'), ('../fone-versatil', 'Fone USB-C para trabalho, jogos e corrida')],
         prob='Produto parecido com o do concorrente precisa mostrar por que vale o clique.',
         sol='Séries de anúncios com ficha técnica, usos e destaque dos recursos de cada produto.', link=None),
]
PENDING_3D = dict(id='kora', cat='Publicidade 3D', f='3d', name='KORA Skin', line='Packshot 3D de produto em Blender.', badge='Projeto conceitual', size='')
PENDING_MOTION = dict(id='nomade-motion', cat='Motion graphics', f='motion', name='Nômade: abertura animada', line='Revelação da marca em vídeo curto.', badge='Projeto conceitual', size='')

FAQ = [
    ('Vocês atendem fora de Passos, MG?', 'Sim. O estúdio fica em Passos e o atendimento é online para todo o Brasil. Tudo é combinado pelo WhatsApp.'),
    ('Como funciona o pagamento?', 'Você paga 50% no Pix para começar e o restante na entrega. Serviços com mensalidade (site e agente de IA) têm o valor mensal informado antes de fechar.'),
    ('O site tem mensalidade?', 'Sim. A manutenção custa R$ 59 por mês e cobre hospedagem, certificado de segurança, backup e até 2 alterações por mês. O domínio .com.br custa R$ 40 por ano, a preço de custo.'),
    ('Quanto custa um aplicativo?', 'Depende do que o app precisa fazer. Primeiro conversamos sobre o seu negócio, avaliamos o que é viável e só então enviamos escopo, prazo e valor por escrito.'),
    ('Vocês publicam o app na Google Play?', 'Ajudamos a preparar e enviar o app, conforme o escopo contratado. A publicação depende das políticas do Google, da verificação da conta de desenvolvedor e da aprovação da loja, então não existe aprovação garantida.'),
    ('Qual é o prazo?', 'Pacotes de artes ficam prontos em até 48 horas. Sites, aplicativos e agentes de IA têm o prazo combinado no orçamento, conforme o tamanho do projeto.'),
    ('Posso pedir ajustes?', 'Pode. Cada entrega inclui rodadas de ajuste para a peça ficar do jeito que você precisa.'),
    ('Preciso ter logo para começar?', 'Não. Se você ainda não tem, criamos a identidade junto com o restante do projeto.'),
]


def fronts_html():
    out = ''
    for i, f in enumerate(FRONTS):
        lis = ''.join(f'<li>{e(x)}</li>' for x in f['items'])
        if f.get('chat'):
            msgs = ''.join(f'<p class="msg msg--{d}">{e(m)}<time class="num">{h}</time></p>' for d, m, h in CHAT)
            media = (f'<div class="front__media front__media--chat"><div class="chat"><div class="chat__top"><span class="chat__av">IA</span><div><b>Atendente virtual</b><small>online agora</small></div></div>{msgs}</div>'
                     f'<p class="chat__note">Conversa ilustrativa de um agente de IA no WhatsApp de uma barbearia fictícia.</p></div>')
        else:
            media = (f'<figure class="front__media"><img src="/img/pf/{f["img"]}.webp" srcset="/img/pf/{f["img"]}-800.webp 800w, /img/pf/{f["img"]}.webp 1600w" sizes="(max-width: 960px) 100vw, 680px" '
                     f'alt="{e(f["alt"])}" width="1600" height="1000" loading="lazy" decoding="async"><figcaption>{e(f["cap"])}</figcaption></figure>')
        flip = ' front--flip' if i % 2 else ''
        out += f'''<article class="front{flip}" id="frente-{f['id']}">
        <div>
          <span class="front__n">{e(f['n'])}</span>
          <h3>{e(f['title'])}</h3>
          <p class="front__lead">{e(f['lead'])}</p>
          <ul class="front__list" aria-label="O que entra">{lis}</ul>
          <p class="front__price"><b class="num">{e(f['price'])}</b><span>{e(f['note'])}</span></p>
          <div class="front__acts"><a class="btn" href="{wa(f['msg'])}" target="_blank" rel="noopener" data-track="whatsapp" data-service="{f['id']}" data-place="servicos">{e(f['cta'])}</a><a class="link" href="{f['more'][0]}">{e(f['more'][1])}</a></div>
        </div>
        {media}
      </article>
'''
    return out


def solve_html():
    tabs = ''.join(f'<button type="button" role="tab" id="st-{s["id"]}" aria-selected="{"true" if i == 0 else "false"}" aria-controls="sp-{s["id"]}" tabindex="{0 if i == 0 else -1}">{e(s["name"])}</button>' for i, s in enumerate(SEGS))
    panels = ''
    for i, s in enumerate(SEGS):
        lis = ''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in s['sol'])
        if s.get('fig'):
            media = f'<figure class="solve__media"><div class="hl-fig" data-hairline="{s["fig"]}" aria-label="Ilustração de um celular em camadas"></div><figcaption>{e(s["cap"])}</figcaption></figure>'
        else:
            media = f'<figure class="solve__media"><img src="{s["img"]}" alt="{e(s["alt"])}" width="800" height="1000" loading="lazy" decoding="async"><figcaption>{e(s["cap"])}</figcaption></figure>'
        msg = f'Olá! Tenho um negócio de {s["name"].lower()} e quero ver o que a MPMC ARTS pode fazer por ele.'
        panels += f'''<div class="solve__panel" role="tabpanel" id="sp-{s['id']}" aria-labelledby="st-{s['id']}"{"" if i == 0 else " hidden"}>
          <div><h3>{e(s['title'])}</h3><p>{e(s['text'])}</p><ul class="solve__list">{lis}</ul>
          <a class="btn" href="{wa(msg)}" target="_blank" rel="noopener" data-track="whatsapp" data-service="segmento-{s['id']}" data-place="seletor">Falar sobre o meu negócio</a></div>
          {media}
        </div>'''
    return f'<div class="solve"><div class="solve__tabs" role="tablist" aria-label="Tipo de negócio">{tabs}</div><div>{panels}</div></div>'


def work_card(w, base='/img/pf/'):
    size = {'wide': ' work--wide', 'half': ' work--half'}.get(w['size'], '')
    real = ' work__badge--real' if w['badge'] == 'Peça real' else ''
    cover = w['imgs'][0][0]
    if cover.startswith('../'):
        src = '/img/' + cover[3:] + '.webp'; srcset = ''
    else:
        src = base + cover + '-800.webp'; srcset = f' srcset="{base}{cover}-800.webp 800w, {base}{cover}.webp 1600w" sizes="(max-width: 960px) 100vw, 800px"'
    return f'''<li class="work{size}" data-cat="{w['f']}">
          <button type="button" class="work__btn" data-work="{w['id']}" aria-haspopup="dialog">
            <span class="work__img"><img src="{src}"{srcset} alt="{e(w['imgs'][0][1])}" width="1600" height="1000" loading="lazy" decoding="async"><span class="work__badge{real}">{e(w['badge'])}</span></span>
            <span class="work__meta"><b>{e(w['name'])}</b><span>{e(w['cat'])}</span></span>
            <span class="work__line">{e(w['line'])}</span>
          </button>
        </li>'''


def works_data(works):
    data = {}
    for w in works:
        imgs = []
        for f, a in w['imgs']:
            imgs.append({'src': ('/img/' + f[3:] + '.webp') if f.startswith('../') else (f if f.startswith('/') else f'/img/pf/{f}.webp'), 'alt': a})
        data[w['id']] = {'name': w['name'], 'cat': w['cat'], 'badge': w['badge'], 'prob': w['prob'], 'sol': w['sol'], 'imgs': imgs,
                         'video': w.get('video'), 'link': w['link']}
    return json.dumps(data, ensure_ascii=False)


def dialog():
    return '''<dialog class="pdlg" id="pdlg" aria-labelledby="pdlg-t">
  <div class="pdlg__in">
    <div class="pdlg__gal" data-gal></div>
    <div class="pdlg__txt"><button type="button" class="pdlg__close" data-close aria-label="Fechar">×</button>
      <span class="label" data-badge></span><h3 id="pdlg-t" data-name></h3><p class="small" data-cat></p>
      <dl><dt>O problema</dt><dd data-prob></dd><dt>A solução</dt><dd data-sol></dd></dl>
      <div class="pdlg__acts"><a class="btn" data-link hidden></a><a class="btn btn--ghost" href="/#orcamento" data-close-go>Quero um projeto assim</a></div>
    </div>
  </div>
</dialog>'''


def appdemo_html(img='/img/apps'):
    picks = ''.join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-app-pick="{a["id"]}"><b>{e(a["name"])}</b><small>{e(a["seg"])}</small><em>{e(a["line"])}</em></button>' for i, a in enumerate(APPS))
    phones = ''.join(phone(a, img, '1').replace('<div class="phone"', f'<div class="phone"{"" if i == 0 else " hidden"}', 1) for i, a in enumerate(APPS))
    scr = APPS[0]['screens']
    btns = ''.join(f'<button type="button" aria-pressed="{"true" if n == 0 else "false"}" data-screen-go="{n + 1}"><i>{n + 1}</i><span data-screen-name>{e(s)}</span></button>' for n, s in enumerate(scr))
    names = json.dumps({a['id']: a['screens'] for a in APPS}, ensure_ascii=False)
    return f'''<div class="appdemo" data-appdemo data-screen-names='{e(names)}'>
        <div class="appdemo__pick" aria-label="Escolha um aplicativo">{picks}</div>
        <div class="appdemo__stage">{phones}</div>
        <div><div class="appdemo__screens" aria-label="Telas do aplicativo">{btns}</div>
          <p class="appdemo__note">Toque nos botões dentro do celular para navegar. Marcas, nomes e valores são fictícios.</p></div>
      </div>'''


def index(extra_works=()):
    # Hero: vitrine por segmento
    hero_sets = [('barbearia', 'Barbearia', APPS[0], 'poster-navalha'), ('restaurante', 'Restaurante', APPS[1], 'poster-brasa'), ('loja', 'Loja', APPS[2], 'poster-vertice')]
    segbtn = ''.join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-seg="{k}">{n}</button>' for i, (k, n, a, p) in enumerate(hero_sets))
    stage = ''
    for i, (k, n, a, p) in enumerate(hero_sets):
        hid = '' if i == 0 else ' hidden'
        load = 'eager" fetchpriority="high' if i == 0 else 'lazy'
        ph = phone(a, '/img/apps', '2', label=f'Tela do aplicativo conceitual {a["name"]}')
        if i == 0:
            ph = ph.replace('loading="lazy"', 'loading="eager"')
        stage += f'''<div data-seg-panel="{k}"{hid}>
            <div class="stage__poster"><img src="/img/pf/{p}-800.webp" alt="Arte publicitária conceitual de {e(a["name"])}" width="800" height="1000" loading="{load}" decoding="async"></div>
            <div class="stage__phone">{ph}</div>
            <p class="stage__cap"><b>{e(a["name"])}</b>, {e(a["seg"].lower())}: arte e aplicativo conceituais criados pela MPMC. Marca fictícia.</p>
          </div>'''
    fronts_li = ''.join(f'<li>{svg(k)}{t}</li>' for k, t in [('design', 'Design e identidade'), ('site', 'Sites'), ('app', 'Aplicativos'), ('ia', 'IA e automação')])

    works = list(WORKS) + list(extra_works)
    cards = ''.join(work_card(w) for w in works)
    filters = [('todos', 'Todos'), ('identidade', 'Identidade'), ('publicidade', 'Publicidade'), ('apps', 'Aplicativos'), ('sites', 'Sites')] + ([('3d', '3D')] if any(w['f'] == '3d' for w in works) else []) + ([('motion', 'Motion')] if any(w['f'] == 'motion' for w in works) else []) + [('estudio', 'Peças reais')]
    fbtn = ''.join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-filter="{k}">{t}</button>' for i, (k, t) in enumerate(filters))

    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)

    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "ProfessionalService", "@id": f"{SITE}/#empresa", "name": "MPMC ARTS", "slogan": "Design que vende.",
         "url": f"{SITE}/", "logo": f"{SITE}/img/logo.png", "image": f"{SITE}/img/og.jpg",
         "description": "Estúdio de design e tecnologia em Passos, MG: identidade visual, artes, criação de sites, aplicativos mobile e automação com IA para empresas de todo o Brasil.",
         "telephone": "+55-35-99868-5089", "priceRange": "R$ 150 a R$ 1.200",
         "address": {"@type": "PostalAddress", "addressLocality": "Passos", "addressRegion": "MG", "addressCountry": "BR"},
         "areaServed": [{"@type": "City", "name": "Passos"}, {"@type": "State", "name": "Minas Gerais"}, {"@type": "Country", "name": "Brasil"}],
         "sameAs": ["https://www.instagram.com/mpmc.arts/"],
         "knowsAbout": ["Design gráfico", "Identidade visual", "Criação de sites", "Desenvolvimento de aplicativos", "Aplicativos Android", "Automação com inteligência artificial"],
         "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Serviços", "itemListElement": [
             {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Artes para redes sociais"}, "price": "150", "priceCurrency": "BRL"},
             {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Criação de sites"}, "price": "240", "priceCurrency": "BRL"},
             {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Agente de IA no WhatsApp"}, "price": "360", "priceCurrency": "BRL"},
             {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Desenvolvimento de aplicativos mobile"}}]}},
        {"@type": "WebSite", "@id": f"{SITE}/#site", "url": f"{SITE}/", "name": "MPMC ARTS", "inLanguage": "pt-BR", "publisher": {"@id": f"{SITE}/#empresa"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    ]}
    title = 'MPMC ARTS | Design, sites, aplicativos e IA em Passos MG'
    desc = 'Estúdio de design e tecnologia em Passos, MG. Identidade visual, artes, sites, aplicativos mobile e automação com IA para negócios de todo o Brasil.'
    page = head(title, desc, '/', ld, ('/css/apps.css',), '/img/pf/poster-navalha-800.webp') + nav('/') + f'''<main id="conteudo">
<section class="hero" aria-labelledby="hero-t">
  <div class="container hero__grid">
    <div>
      <p class="hero__tag"><img src="/img/logo.png" alt="" width="26" height="23">Design que vende.</p>
      <h1 id="hero-t">Do logo ao app, sua marca pronta para vender.</h1>
      <p class="lead">Identidade visual, sites, aplicativos e automação com IA para negócios de Passos e de todo o Brasil.</p>
      <div class="hero__acts"><a class="btn" href="#orcamento" data-track="cta" data-place="hero">Pedir orçamento</a><a class="btn btn--ghost" href="#portfolio" data-track="cta" data-place="hero-portfolio">Ver projetos</a></div>
      <ul class="hero__fronts" aria-label="O que fazemos">{fronts_li}</ul>
    </div>
    <div class="seg__wrap">
      <p class="seg__label" id="seg-l">Veja como fica para:</p>
      <div class="seg" role="group" aria-labelledby="seg-l">{segbtn}</div>
      <div class="stage" data-stage>{stage}</div>
    </div>
  </div>
</section>

<section class="section" id="servicos" aria-labelledby="serv-t">
  <div class="container">
    <div class="sec-head"><h2 id="serv-t">Quatro frentes, um padrão de qualidade.</h2><p>Comece por uma e some as outras quando fizer sentido. Tudo com a mesma identidade, para o cliente reconhecer sua empresa em qualquer lugar.</p></div>
    {fronts_html()}
  </div>
</section>

<section class="section section--navy" id="solucoes" aria-labelledby="sol-t">
  <div class="container">
    <div class="sec-head"><h2 id="sol-t">O que podemos fazer pelo seu tipo de negócio.</h2><p>Escolha o segmento e veja exemplos de design, site, aplicativo e IA que fazem sentido para ele.</p></div>
    {solve_html()}
  </div>
</section>

<section class="section" id="portfolio" aria-labelledby="work-t">
  <div class="container">
    <div class="sec-head"><h2 id="work-t">Trabalhos que mostram o que entregamos.</h2><p>Projetos conceituais com marcas fictícias criadas pelo estúdio, e peças reais da própria MPMC. Clique para ver o problema e a solução de cada um.</p></div>
    <div class="filters" role="group" aria-label="Filtrar trabalhos">{fbtn}</div>
    <ul class="works" data-works>{cards}</ul>
    <div class="works__more"><a class="btn btn--ghost" href="/portfolio/">Ver o portfólio completo</a></div>
  </div>
</section>

<section class="section section--deep" id="aplicativos" aria-labelledby="app-t">
  <div class="container">
    <div class="sec-head"><h2 id="app-t">Teste um aplicativo agora, aqui mesmo.</h2><p>Três conceitos completos, cada um com identidade própria. Escolha o negócio e navegue pelas telas como se o app estivesse no seu celular.</p></div>
    {appdemo_html()}
    <div class="works__more"><a class="btn" href="/aplicativos/">Aplicativos para empresas</a><a class="link" href="/aplicativos/#google-play">Como funciona a publicação na Google Play</a></div>
  </div>
</section>

<section class="section" id="precos" aria-labelledby="price-t">
  <div class="container">
    <div class="sec-head"><h2 id="price-t">Preços às claras.</h2><p>Os valores abaixo são os mesmos para Passos e para o resto do Brasil. Pagamento de 50% no Pix para começar e o restante na entrega.</p></div>
    <div class="prices">
      <div class="price"><h3>Básico</h3><p>Para começar a postar com padrão.</p><p class="price__v num"><small>R$</small>150</p><p class="price__n">pronto em até 48 horas</p><ul><li>5 posts para o feed</li><li>Identidade aplicada em todas as peças</li><li>Arquivos prontos para postar</li></ul><a class="btn btn--ghost" href="{wa('Olá! Quero o pacote Básico de artes (R$ 150).')}" target="_blank" rel="noopener" data-track="whatsapp" data-service="pacote-basico" data-place="precos">Quero o Básico</a></div>
      <div class="price price--hl"><h3>Conteúdo do mês</h3><p>Feed e stories com a mesma cara.</p><p class="price__v num"><small>R$</small>250</p><p class="price__n">o mais pedido</p><ul><li>8 posts para o feed</li><li>4 stories</li><li>Calendário de postagem sugerido</li></ul><a class="btn" href="{wa('Olá! Quero o pacote de 8 posts e 4 stories (R$ 250).')}" target="_blank" rel="noopener" data-track="whatsapp" data-service="pacote-8" data-place="precos">Quero este pacote</a></div>
      <div class="price"><h3>Completo</h3><p>Para quem quer vídeo também.</p><p class="price__v num"><small>R$</small>400</p><p class="price__n">artes e vídeos curtos</p><ul><li>8 posts e 4 stories</li><li>2 vídeos curtos para Reels</li><li>Legendas sugeridas</li></ul><a class="btn btn--ghost" href="{wa('Olá! Quero o pacote Completo (R$ 400).')}" target="_blank" rel="noopener" data-track="whatsapp" data-service="pacote-completo" data-place="precos">Quero o Completo</a></div>
    </div>
    <div class="prices__more">
      <div><b>Site</b><span class="num">Criação a partir de R$ 240 (5 primeiros clientes), manutenção R$ 59/mês e domínio R$ 40/ano.</span></div>
      <div><b>Agente de IA no WhatsApp</b><span class="num">Implantação R$ 360 (5 primeiros clientes) e R$ 150/mês.</span></div>
      <div><b>Identidade visual e aplicativos</b><span>Valor combinado no orçamento, depois de entender o projeto.</span></div>
    </div>
  </div>
</section>

<section class="section section--deep" id="processo" aria-labelledby="steps-t">
  <div class="container">
    <div class="proc">
      <div><h2 id="steps-t">Como trabalhamos, do primeiro oi à entrega.</h2>
        <ol class="steps">
          <li><span><b>Conversa</b><span>Você conta pelo WhatsApp o que precisa e como funciona o seu negócio.</span></span></li>
          <li><span><b>Proposta por escrito</b><span>Escopo, prazo e valor claros, incluindo mensalidades quando houver.</span></span></li>
          <li><span><b>Início com 50%</b><span>O pagamento inicial no Pix reserva a sua vaga na agenda.</span></span></li>
          <li><span><b>Criação e ajustes</b><span>Você acompanha as prévias e pede ajustes antes da entrega final.</span></span></li>
          <li><span><b>Entrega e suporte</b><span>Arquivos, site ou app no ar, com suporte e manutenção combinados.</span></span></li>
        </ol></div>
      <figure class="hl-wrap"><div class="hl-fig" data-hairline="relay" aria-label="Diagrama de um centro com quatro ramos que acendem passo a passo"></div><span class="hl-read" data-hl-read></span><figcaption>Cada etapa libera a próxima. Passe o mouse ou o dedo.</figcaption></figure>
    </div>
    <div class="pillars">
      <div><b>Atendimento direto</b><span>Você fala com quem cria, sem intermediário.</span></div>
      <div><b>Preço publicado</b><span>Valores e mensalidades informados antes de fechar.</span></div>
      <div><b>Marca consistente</b><span>Design, site, app e IA com a mesma identidade.</span></div>
      <div><b>Suporte e manutenção</b><span>Site e agente de IA seguem cuidados depois da entrega.</span></div>
    </div>
  </div>
</section>

<section class="section" id="orcamento" aria-labelledby="quote-t">
  <div class="container quote">
    <div class="quote__aside"><h2 id="quote-t">Conte o que você precisa.</h2><p>Preencha e o WhatsApp abre com a sua mensagem pronta. Nada é enviado para servidor: você revisa e manda.</p>
      <ul><li><b>Resposta</b> em horário comercial, no mesmo dia.</li><li><b>Sem compromisso:</b> o orçamento é gratuito.</li><li><b>WhatsApp oficial:</b> (35) 9 9868-5089.</li></ul></div>
    <form class="form" id="lead-form" novalidate>
      <div class="field"><label for="f-nome">Nome</label><input id="f-nome" name="nome" autocomplete="name" required></div>
      <div class="field"><label for="f-neg">Empresa</label><input id="f-neg" name="negocio" autocomplete="organization" required></div>
      <div class="field"><label for="f-tel">WhatsApp</label><input id="f-tel" name="whatsapp" type="tel" inputmode="tel" autocomplete="tel" placeholder="(35) 9 0000-0000" required></div>
      <div class="field"><label for="f-svc">Serviço desejado</label><select id="f-svc" name="servico" required><option value="">Escolha uma opção</option><option>Artes e redes sociais</option><option>Logo e identidade visual</option><option>Site ou landing page</option><option>Aplicativo mobile</option><option>Agente de IA ou automação</option><option>Melhoria de fotos com IA</option><option>Ainda não sei, quero ajuda</option></select></div>
      <div class="field field--full"><label for="f-msg">Descreva sua necessidade <small>(opcional)</small></label><textarea id="f-msg" name="mensagem" maxlength="600" placeholder="Ex.: tenho uma barbearia e quero um app de agendamento."></textarea></div>
      <p class="form__err" id="f-err" role="alert" hidden></p>
      <div class="form__foot"><p>Ao enviar, você abre uma conversa no WhatsApp com a MPMC ARTS. Veja a <a href="/privacidade/">privacidade</a>.</p><button class="btn" type="submit">Abrir no WhatsApp</button></div>
    </form>
  </div>
</section>

<section class="section section--deep" id="duvidas" aria-labelledby="faq-t">
  <div class="container faq"><h2 id="faq-t">Perguntas frequentes.</h2><div>{faq}</div></div>
</section>

<section class="section" id="avaliacoes" aria-labelledby="rev-t">
  <div class="container">
    <div class="sec-head"><h2 id="rev-t">Avaliações de clientes.</h2><p>Só publicamos avaliações reais, com autorização de quem escreveu.</p></div>
    <ul class="reviews" id="reviews-list" hidden></ul>
    <div class="reviews__empty" id="reviews-empty"><div><h3>As primeiras avaliações aparecem aqui.</h3><p>Já trabalhou com a MPMC ARTS? Conte como foi pelo WhatsApp e, com a sua autorização, sua avaliação entra nesta seção.</p></div><a class="btn btn--ghost" href="{wa('Olá! Quero deixar uma avaliação sobre o trabalho da MPMC ARTS.')}" target="_blank" rel="noopener" data-track="whatsapp" data-place="avaliacoes">Enviar minha avaliação</a></div>
  </div>
</section>
</main>
{dialog()}
<script type="application/json" id="works-data">{works_data(works)}</script>
''' + footer()
    open(os.path.join(ROOT, 'index.html'), 'w').write(page)


def aplicativos():
    trio = ''.join(phone(a, '/img/apps', '1' if i != 1 else '2') for i, a in enumerate(APPS))
    cases = [
        ('Barbearia', 'O cliente marca sem mandar mensagem.', ['Ver serviços e preços', 'Escolher o barbeiro', 'Consultar horários livres', 'Agendar e receber lembrete', 'Consultar o histórico'], 'facilitar agendamentos, organizar a agenda e melhorar a experiência do cliente.'),
        ('Restaurante ou lanchonete', 'Cardápio bonito e pedido organizado.', ['Consultar o cardápio com fotos', 'Fazer pedidos, se houver integração com o sistema da loja', 'Acompanhar o pedido, quando integrado', 'Ver promoções', 'Participar do programa de fidelidade'], 'facilitar pedidos, melhorar a comunicação e estimular a recompra.'),
        ('Academia', 'Aluno organizado e por perto.', ['Cadastro de alunos', 'Consulta de planos', 'Agendamento de aulas', 'Acompanhamento de atividades', 'Avisos e área do aluno'], 'melhorar a organização e fortalecer o relacionamento com os alunos.'),
        ('Loja de roupas', 'Vitrine no bolso do cliente.', ['Catálogo por categorias', 'Favoritos e ofertas', 'Cadastro de clientes', 'Checkout, se houver integração disponível'], 'ampliar os canais de venda e facilitar o acesso aos produtos.'),
        ('Prestadores de serviços', 'Atendimento centralizado.', ['Apresentação dos serviços', 'Solicitação de orçamento', 'Agendamento', 'Histórico de solicitações e área do cliente', 'Notificações'], 'centralizar o atendimento e organizar a jornada do cliente.'),
    ]
    ch = ''
    for i, (n, t, items, ben) in enumerate(cases):
        lis = ''.join(f'<li>{e(x)}</li>' for x in items)
        if i == 0:
            ch += f'<article class="case"><div><span class="label">{e(n)}</span><h3>{e(t)}</h3><ul>{lis}</ul><p class="case__benefit"><b>Benefício:</b> {e(ben)}</p></div><figure class="solve__media"><img src="/img/pf/app-navalha-800.webp" alt="Telas do aplicativo conceitual Navalha Norte" width="800" height="500" loading="lazy" decoding="async"><figcaption>Conceito: Navalha Norte (marca fictícia)</figcaption></figure></article>'
        else:
            ch += f'<article class="case"><span class="label">{e(n)}</span><h3>{e(t)}</h3><ul>{lis}</ul><p class="case__benefit"><b>Benefício:</b> {e(ben)}</p></article>'
    feats = [('Android', 'Publicação na Google Play.'), ('iOS', 'Publicação na App Store, quando fizer parte do escopo.'), ('Multiplataforma', 'Um código para Android e iOS, quando o projeto permite.'),
             ('Cadastro e login', 'Contas de cliente com autenticação.'), ('Notificações push', 'Lembretes, ofertas e avisos.'), ('Painel administrativo', 'Para você cadastrar serviços, produtos e horários.'),
             ('Integrações', 'Com sistemas e APIs que o seu negócio já usa, quando eles permitem.'), ('Pagamentos', 'Integrados a um meio de pagamento, quando avaliado e contratado.'), ('Manutenção', 'Atualizações exigidas pelas lojas e ajustes depois do lançamento.')]
    fh = ''.join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in feats)
    play = [
        ('Conta de desenvolvedor', 'É preciso uma conta no Google Play Console, com taxa única de registro paga ao Google, verificação do nome e endereço legais e confirmação de e-mail e telefone. Contas de empresa também pedem o número D-U-N-S, emitido gratuitamente pela Dun & Bradstreet.'),
        ('Pacote do app (AAB)', 'Apps novos são enviados no formato Android App Bundle e usam a Assinatura de apps do Google Play.'),
        ('Nível de API do Android', 'Desde 31/08/2026, apps novos e atualizações precisam mirar o Android 16 (API 36) ou superior. O Google sobe essa exigência todo ano.'),
        ('Política de privacidade e Segurança dos dados', 'O app precisa de uma política de privacidade publicada e do formulário Data Safety, que diz quais dados ele coleta e por quê.'),
        ('Classificação indicativa e permissões', 'Questionário de classificação de conteúdo e justificativa das permissões sensíveis que o app usa.'),
        ('Testes', 'Testes internos, fechados e abertos. Contas pessoais criadas depois de 13/11/2023 precisam de um teste fechado com pelo menos 12 testadores durante 14 dias seguidos antes de publicar.'),
        ('Revisão do Google', 'O Google analisa o app antes de liberar. O prazo varia e a aprovação depende do cumprimento das políticas.'),
        ('Atualizações', 'Depois de publicado, o app recebe correções e atualizações exigidas pelas novas versões do Android e pelas políticas da loja.'),
    ]
    ph = ''.join(f'<li><span><b>{e(a)}</b><span>{e(b)}</span></span></li>' for a, b in play)
    faq = [
        ('Quanto tempo leva para fazer um app?', 'Depende das funções. Um app com poucas telas e sem integrações é bem mais rápido que um app com pedidos, pagamento e painel. O prazo vem por escrito no orçamento.'),
        ('O app fica no meu nome?', 'O recomendado é publicar na conta de desenvolvedor da sua empresa, para que o app seja seu. Ajudamos a criar e configurar a conta.'),
        ('Tem mensalidade?', 'Apps com servidor, banco de dados ou notificações têm custos mensais de infraestrutura e manutenção. Eles aparecem no orçamento antes de fechar.'),
        ('Vocês garantem a aprovação na loja?', 'Não. Ninguém pode garantir: a aprovação é do Google e da Apple. Preparamos o app para seguir as políticas e acompanhamos a revisão.'),
        ('Dá para começar com um site e depois ter o app?', 'Dá. Muitas vezes um site com agendamento ou catálogo resolve no começo, e o app vem quando o volume de clientes justifica.'),
    ]
    fq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": "Desenvolvimento de aplicativos mobile", "serviceType": "Desenvolvimento de aplicativos Android e iOS",
         "provider": {"@type": "ProfessionalService", "@id": f"{SITE}/#empresa", "name": "MPMC ARTS"},
         "areaServed": [{"@type": "City", "name": "Passos"}, {"@type": "Country", "name": "Brasil"}], "url": f"{SITE}/aplicativos/"},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": f"{SITE}/"}, {"@type": "ListItem", "position": 2, "name": "Aplicativos", "item": f"{SITE}/aplicativos/"}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
    title = 'Criação de aplicativos para empresas | MPMC ARTS, Passos MG'
    desc = 'Aplicativos Android e iOS para barbearias, restaurantes, lojas, academias e prestadores de serviços. Protótipos para testar e apoio na publicação na Google Play.'
    page = head(title, desc, '/aplicativos/', ld, ('/css/apps.css',)) + nav('/aplicativos/') + f'''<main id="conteudo">
<section class="page-hero" aria-labelledby="ap-t">
  <div class="container page-hero__grid">
    <div><p class="crumbs"><a href="/">Início</a> / Aplicativos</p>
      <h1 id="ap-t">Um aplicativo com a cara do seu negócio.</h1>
      <p class="lead">Agendamento, pedidos, catálogo e fidelidade no celular do seu cliente. Avaliamos o que é viável antes de começar e ajudamos na publicação.</p>
      <div class="hero__acts"><a class="btn" href="{wa('Olá! Quero conversar sobre um aplicativo para o meu negócio.')}" target="_blank" rel="noopener" data-track="whatsapp" data-service="apps" data-place="apps-hero">Conversar sobre meu app</a><a class="btn btn--ghost" href="#testar">Testar os protótipos</a></div></div>
    <div class="trio" aria-label="Três aplicativos conceituais">{trio}</div>
  </div>
</section>
<section class="section section--deep" id="testar" aria-labelledby="t-t">
  <div class="container"><div class="sec-head"><h2 id="t-t">Três conceitos para testar.</h2><p>Projetos de portfólio com marcas fictícias, não aplicativos de clientes. Cada um tem identidade própria e telas que conversam entre si.</p></div>
  {appdemo_html()}</div>
</section>
<section class="section" aria-labelledby="c-t">
  <div class="container"><div class="sec-head"><h2 id="c-t">O que um app pode fazer pelo seu segmento.</h2><p>Exemplos de funções. O que entra no seu app depende de uma avaliação técnica e do escopo contratado.</p></div>
  <div class="cases">{ch}</div></div>
</section>
<section class="section section--deep" aria-labelledby="f-t">
  <div class="container"><div class="sec-head"><h2 id="f-t">Recursos que podemos incluir.</h2><p>Combinados conforme a necessidade e a viabilidade de cada projeto.</p></div><div class="feat">{fh}</div></div>
</section>
<section class="section" id="google-play" aria-labelledby="gp-t">
  <div class="container play">
    <div><h2 id="gp-t">Da criação à Google Play, com cada etapa explicada.</h2>
      <p class="lead" style="margin:20px 0 36px">Desenvolvemos o app e ajudamos a preparar e enviar para a loja, conforme o escopo contratado. Estas são as exigências atuais do Google para publicar.</p>
      <ol class="play__steps">{ph}</ol>
      <p class="sources">Fontes oficiais: <a href="https://support.google.com/googleplay/android-developer/" target="_blank" rel="noopener">Central de Ajuda do Play Console</a> e <a href="https://developer.android.com/distribute/console" target="_blank" rel="noopener">Android Developers</a>. Regras conferidas em dezembro de 2026 e sujeitas a mudanças do Google.</p>
    </div>
    <aside class="play__aside">
      <figure class="hl-wrap"><div class="hl-fig" data-hairline="padlock" aria-label="Cadeado que se abre quando o ponteiro chega perto"></div><figcaption>Segurança dos dados vem antes da publicação.</figcaption></figure>
      <div class="notice"><b>O que não prometemos</b><ul><li>Aprovação garantida: quem aprova é o Google.</li><li>Selo, certificado ou parceria com o Google: não temos.</li><li>Apps publicados em nosso nome: hoje a MPMC não tem apps próprios na loja.</li></ul></div>
    </aside>
  </div>
  <div class="container"><div class="owner">
    <div><span class="tag">Recomendado</span><b>Conta da sua empresa</b><p>Você cria a conta de desenvolvedor no nome do seu negócio e nos dá acesso como colaborador. O app, as avaliações e os dados ficam com você.</p></div>
    <div><span class="tag">Alternativa</span><b>Conta de terceiros</b><p>Publicar na conta de outra pessoa deixa o app dependente dela. Se precisar mudar depois, o Google permite transferir o app entre contas, com regras próprias.</p></div>
  </div></div>
</section>
<section class="section section--deep" aria-labelledby="fa-t"><div class="container faq"><h2 id="fa-t">Dúvidas sobre aplicativos.</h2><div>{fq}</div></div></section>
<section class="section" aria-labelledby="end-t"><div class="container"><div class="reviews__empty"><div><h3 id="end-t">Vamos ver se um app faz sentido para você?</h3><p>Conte como funciona o seu atendimento. Se um site ou um agente de IA resolver melhor, dizemos isso também.</p></div><a class="btn" href="/#orcamento" data-track="cta" data-place="apps-fim">Pedir orçamento</a></div></div></section>
</main>
''' + footer()
    os.makedirs(os.path.join(ROOT, 'aplicativos'), exist_ok=True)
    open(os.path.join(ROOT, 'aplicativos', 'index.html'), 'w').write(page.replace(' style="margin:20px 0 36px"', ''))


def portfolio(extra_works=()):
    works = list(WORKS) + list(extra_works)
    cards = ''.join(work_card(w) for w in works)
    cats = [('todos', 'Todos'), ('identidade', 'Identidade'), ('publicidade', 'Publicidade'), ('apps', 'Aplicativos'), ('sites', 'Sites')]
    if any(w['f'] == '3d' for w in works): cats.append(('3d', '3D'))
    if any(w['f'] == 'motion' for w in works): cats.append(('motion', 'Motion'))
    cats.append(('estudio', 'Peças reais'))
    fbtn = ''.join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-filter="{k}">{t}</button>' for i, (k, t) in enumerate(cats))
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Portfólio MPMC ARTS", "url": f"{SITE}/portfolio/",
          "isPartOf": {"@id": f"{SITE}/#site"}}
    credits = ('Fotografias usadas dentro das peças conceituais: Unsplash (licença Unsplash), lista completa em /portfolio/creditos.txt. '
               'Logos, layouts, telas e marcas fictícias: MPMC ARTS.')
    title = 'Portfólio | MPMC ARTS: identidade visual, artes, sites e aplicativos'
    desc = 'Projetos da MPMC ARTS: identidade visual, artes publicitárias, sites, aplicativos mobile, 3D e motion. Conceitos com marcas fictícias e peças reais do estúdio.'
    page = head(title, desc, '/portfolio/', ld, ('/css/apps.css',)) + nav('/portfolio/') + f'''<main id="conteudo">
<section class="page-hero" aria-labelledby="pf-t"><div class="container">
  <p class="crumbs"><a href="/">Início</a> / Portfólio</p>
  <h1 id="pf-t">Portfólio.</h1>
  <p class="lead">Projetos conceituais com marcas fictícias, criados para mostrar o que o estúdio faz em cada frente, e peças reais da MPMC. Nenhum resultado de cliente é inventado aqui.</p>
</div></section>
<section class="section" aria-label="Projetos"><div class="container">
  <div class="filters" role="group" aria-label="Filtrar trabalhos">{fbtn}</div>
  <ul class="works" data-works>{cards}</ul>
  <p class="sources" id="creditos">{e(credits)}</p>
</div></section>
<section class="section section--deep"><div class="container"><div class="reviews__empty"><div><h3>Quer um projeto assim para a sua empresa?</h3><p>Conte o que você precisa e receba um orçamento sem compromisso.</p></div><a class="btn" href="/#orcamento" data-track="cta" data-place="portfolio-fim">Pedir orçamento</a></div></div></section>
</main>
{dialog()}
<script type="application/json" id="works-data">{works_data(works)}</script>
''' + footer()
    open(os.path.join(ROOT, 'portfolio', 'index.html'), 'w').write(page)


if __name__ == '__main__':
    extra = []
    meta = os.path.join(ROOT, 'img', 'pf', 'extra.json')
    if os.path.exists(meta):
        extra = json.load(open(meta))
    index(extra); aplicativos(); portfolio(extra)
    print('ok')
