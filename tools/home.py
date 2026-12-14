#!/usr/bin/env python3
"""Gera index.html (página inicial MPMC ARTS, v6 Hallmark). Uso: python3 home.py <pasta-do-site>"""
import json, sys, html
from urllib.parse import quote

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
WA = '5535998685089'

def wa(msg):
    return f'https://wa.me/{WA}?text={quote(msg)}'

FAQ = [
    ("Vocês atendem fora de Passos MG?", "Sim. O atendimento é 100% online, para Passos e todo o Brasil. Tudo é combinado pelo WhatsApp."),
    ("Como funciona o pagamento?", "Você paga 50% no Pix para começar e o restante na entrega. Serviços com mensalidade (site e agente de IA) têm o valor mensal informado antes de fechar."),
    ("Qual é o prazo?", "Pacotes de artes ficam prontos em até 48 horas. Sites e agentes de IA têm o prazo combinado no orçamento, conforme o tamanho do projeto."),
    ("Posso pedir ajustes?", "Pode. Cada entrega inclui rodadas de ajuste para a peça ficar do jeito que você precisa."),
    ("O site tem mensalidade?", "Sim. A manutenção custa R$ 59 por mês e cobre hospedagem, certificado de segurança, backup e até 2 alterações por mês. O domínio .com.br custa R$ 40 por ano, a preço de custo."),
    ("Preciso ter logo para pedir artes?", "Não. Se você ainda não tem, criamos a logo junto ou organizamos o nome da empresa até lá."),
]

# Serviços reais (conferidos em /servicos/, /sites/ e /agente-ia/). Preço só onde já é público.
CATS = [
    dict(id='marketing', tab='Marketing e conteúdo', title='Artes que fazem o cliente confiar antes de perguntar o preço.',
         problem='Post feito às pressas passa a impressão de empresa amadora, e o cliente vai para o concorrente.',
         gets=['Posts e stories para Instagram', 'Logo e identidade visual', 'Cardápio, banner, flyer e cartão', 'Vídeos curtos para Reels'],
         price='a partir de R$ 150', price_note='pacote de 5 posts, pronto em até 48 horas',
         cta='Quero artes para minha empresa', msg='Olá! Quero um orçamento de artes para a minha empresa.',
         more='/servicos/', more_label='Ver todas as peças'),
    dict(id='presenca', tab='Presença digital', title='Um site que faz sua empresa ser encontrada e levada a sério.',
         problem='Quem pesquisa seu negócio no Google e não acha um site confiável, desconfia.',
         gets=['Site de 1 página ou de até 5 páginas', 'Landing page para campanha', 'Rápido no celular, com botão do WhatsApp', 'Hospedagem, segurança e backup'],
         price='a partir de R$ 240', price_note='criação para os 5 primeiros clientes, mais R$ 59/mês e domínio de R$ 40/ano',
         cta='Quero um site profissional', msg='Olá! Quero criar um site profissional para a minha empresa.',
         more='/sites/', more_label='Como funciona o site'),
    dict(id='ia', tab='IA e automação', title='Um WhatsApp que responde em segundos, até de madrugada.',
         problem='Cliente que espera resposta compra de quem respondeu primeiro.',
         gets=['Agente de IA que responde, tira dúvidas e agenda', 'Passa a conversa para você quando precisa', 'Edição e melhoria de fotos de produtos', 'Artes criadas com IA'],
         price='R$ 360 de implantação', price_note='para os 5 primeiros clientes, mais R$ 150/mês',
         cta='Quero conhecer o agente de IA', msg='Olá! Quero conhecer as soluções de IA da MPMC ARTS.',
         more='/agente-ia/', more_label='Como o agente funciona'),
]

PROJECTS = [
    ('Identidade visual MPMC ARTS', 'Logo, manual de marca e aplicações em papelaria, celular e mídia exterior.', '7 peças', False,
     [('id-cover', 'Capa do manual de identidade visual'), ('id-applications', 'Aplicação da marca em caderno e cartões'), ('id-social', 'Aplicação da marca no perfil de rede social')]),
    ('Campanha ring light', 'Anúncios de produto para venda online: recursos, bateria e usos.', '4 peças', True,
     [('ring-1', 'Anúncio de ring light, iluminação profissional'), ('ring-slots', 'Anúncio de ring light com suportes para acessórios'), ('ring-utilidade', 'Anúncio de ring light em quatro situações de uso')]),
    ('Campanha fone USB-C', 'Série de anúncios com ficha técnica, som e microfone.', '4 peças', True,
     [('fone-1', 'Anúncio de fone USB-C com ficha técnica'), ('fone-mic', 'Anúncio do microfone do fone USB-C'), ('fone-versatil', 'Anúncio do fone USB-C para trabalho, jogos e corrida')]),
]

CHATS = [
    ('Responde na hora', [('in', 'Oi, vocês abrem hoje?', '22:47'), ('out', 'Oi! Abrimos amanhã das 9h às 19h. Quer que eu reserve um horário para você?', '22:47')]),
    ('Tira dúvidas', [('in', 'Quanto fica corte e barba?', '14:02'), ('out', 'Corte e barba saem por R$ 55 e levam uns 50 minutos. Aceitamos Pix e cartão.', '14:02')]),
    ('Agenda horários', [('in', 'Tem horário sábado de manhã?', '09:15'), ('out', 'Tenho às 9h30 e às 11h. Qual fica melhor?', '09:15'), ('in', '9h30', '09:16'), ('out', 'Pronto, sábado às 9h30 está reservado no seu nome.', '09:16')]),
    ('Chama você', [('in', 'Queria fechar um pacote para a minha equipe toda.', '16:40'), ('out', 'Ótimo! Vou chamar o responsável para combinar os detalhes com você.', '16:40')]),
]

e = html.escape

def cat_panel(i, c):
    lis = ''.join(f'<li>{e(g)}</li>' for g in c['gets'])
    hidden = '' if i == 0 else ' hidden'
    return f'''<div class="svc" id="svc-{c['id']}" role="tabpanel" aria-labelledby="tab-{c['id']}"{hidden}>
          <h3>{e(c['title'])}</h3>
          <p class="svc__problem">{e(c['problem'])}</p>
          <ul class="svc__gets">{lis}</ul>
          <div class="svc__foot">
            <p class="svc__price"><span class="num">{e(c['price'])}</span><span class="note">{e(c['price_note'])}</span></p>
            <div class="svc__actions">
              <a class="btn" href="{wa(c['msg'])}" target="_blank" rel="noopener" data-track="whatsapp" data-service="{c['id']}" data-place="servicos">{e(c['cta'])}</a>
              <a class="link" href="{c['more']}">{e(c['more_label'])}</a>
            </div>
          </div>
        </div>'''

def cat_tab(i, c):
    sel = 'true' if i == 0 else 'false'
    tab = '0' if i == 0 else '-1'
    return f'<li role="presentation"><button role="tab" id="tab-{c["id"]}" aria-selected="{sel}" aria-controls="svc-{c["id"]}" tabindex="{tab}">{e(c["tab"])}</button></li>'

def project(p):
    name, desc, meta, sq, imgs = p
    ims = ''.join(f'<a href="img/{f}.webp" class="shot" data-lightbox><img src="img/{f}.webp" alt="{e(a)}" width="900" height="{900 if sq else 1125}" loading="lazy" decoding="async"></a>' for f, a in imgs)
    return f'''<li class="project">
          <div class="project__text"><h3>{e(name)}</h3><p>{e(desc)}</p><p class="project__meta">{meta}</p></div>
          <div class="strip{' strip--sq' if sq else ''}">{ims}</div>
        </li>'''

def chat_tab(i, t):
    sel = 'true' if i == 0 else 'false'
    return f'<li role="presentation"><button role="tab" id="ct{i}" aria-selected="{sel}" aria-controls="cp{i}" tabindex="{0 if i == 0 else -1}">{e(t[0])}</button></li>'

def chat_panel(i, t):
    msgs = ''.join(f'<p class="msg msg--{d}">{e(m)}<span class="time num">{h}</span></p>' for d, m, h in t[1])
    return f'<div class="chat" id="cp{i}" role="tabpanel" aria-labelledby="ct{i}"{"" if i == 0 else " hidden"}>{msgs}</div>'

ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "ProfessionalService", "@id": "https://mpmcarts.com.br/#empresa", "name": "MPMC ARTS", "slogan": "Design que vende.",
     "url": "https://mpmcarts.com.br/", "logo": "https://mpmcarts.com.br/img/logo.png", "image": "https://mpmcarts.com.br/img/og.jpg",
     "description": "Estúdio de design em Passos MG: artes para redes sociais, identidade visual, criação de sites e agente de IA no WhatsApp para pequenos e médios negócios.",
     "telephone": "+55-35-99868-5089", "priceRange": "R$ 150 a R$ 1.200",
     "address": {"@type": "PostalAddress", "addressLocality": "Passos", "addressRegion": "MG", "addressCountry": "BR"},
     "areaServed": [{"@type": "City", "name": "Passos"}, {"@type": "State", "name": "Minas Gerais"}, {"@type": "Country", "name": "Brasil"}],
     "sameAs": ["https://instagram.com/mpmc.arts"],
     "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Serviços", "itemListElement": [
         {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Artes para redes sociais"}, "price": "150", "priceCurrency": "BRL"},
         {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Criação de sites"}, "price": "240", "priceCurrency": "BRL"},
         {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Agente de IA no WhatsApp"}, "price": "360", "priceCurrency": "BRL"}]}},
    {"@type": "WebSite", "@id": "https://mpmcarts.com.br/#site", "url": "https://mpmcarts.com.br/", "name": "MPMC ARTS", "inLanguage": "pt-BR", "publisher": {"@id": "https://mpmcarts.com.br/#empresa"}},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
]}

DESC = "Estúdio de design em Passos MG. Artes para Instagram, identidade visual, sites e agente de IA no WhatsApp para pequenos negócios, com preços às claras."
TITLE = "MPMC ARTS | Design, sites e agente de IA em Passos MG"

page = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' https://static.cloudflareinsights.com; style-src 'self'; font-src 'self'; img-src 'self' data:; connect-src 'self' https://cloudflareinsights.com; object-src 'none'; base-uri 'self'; form-action 'self'; frame-src 'none'; worker-src 'none'; manifest-src 'self'; upgrade-insecure-requests">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="https://mpmcarts.com.br/">
<meta name="robots" content="index,follow">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="MPMC ARTS">
<meta property="og:url" content="https://mpmcarts.com.br/">
<meta property="og:title" content="MPMC ARTS | Design que vende">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://mpmcarts.com.br/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0A0A0A">
<link rel="icon" href="img/favicon.png">
<link rel="apple-touch-icon" href="img/logo.png">
<link rel="preload" href="fonts/montserrat-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="img/id-logo.webp" as="image" fetchpriority="high">
<link rel="stylesheet" href="css/home.css">
<script src="js/home.js" defer></script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#conteudo">Pular para o conteúdo</a>

<header class="nav">
  <div class="container nav__in">
    <a class="brand" href="/" aria-label="MPMC ARTS, página inicial"><img src="img/logo.png" alt="" width="40" height="35"><span>MPMC ARTS</span></a>
    <nav aria-label="Principal">
      <ul class="nav__links">
        <li><a href="#servicos">Serviços</a></li>
        <li><a href="#trabalhos">Trabalhos</a></li>
        <li><a href="/agente-ia/">Agente de IA</a></li>
        <li><a href="/sites/">Sites</a></li>
      </ul>
    </nav>
    <a class="btn btn--sm" href="#orcamento" data-track="cta" data-place="nav">Pedir orçamento</a>
  </div>
</header>

<main id="conteudo">

  <section class="hero" aria-labelledby="hero-t">
    <div class="container hero__grid">
      <div class="hero__text">
        <h1 id="hero-t">Design que vende.</h1>
        <p class="lead">Artes, sites e agente de IA no WhatsApp para pequenos negócios de Passos MG e de todo o Brasil.</p>
        <div class="actions">
          <a class="btn" href="#orcamento" data-track="cta" data-place="hero">Solicitar orçamento</a>
          <a class="btn btn--ghost" href="#servicos" data-track="cta" data-place="hero-servicos">Conhecer os serviços</a>
        </div>
        <p class="hero__fine">Preços e mensalidades informados antes de fechar.</p>
      </div>
      <div class="table" aria-label="Peças criadas pela MPMC ARTS">
        <figure class="piece piece--a"><img src="img/id-logo.webp" alt="Apresentação do logo MPMC ARTS em roxo sobre preto" width="900" height="1125" fetchpriority="high"></figure>
        <figure class="piece piece--b"><img src="img/ring-bateria.webp" alt="Anúncio de ring light com bateria de 10 horas" width="900" height="900"></figure>
        <figure class="piece piece--c"><img src="img/fone-som.webp" alt="Anúncio de fone de ouvido com driver de 40 mm" width="900" height="900"></figure>
      </div>
    </div>
  </section>

  <section class="services" id="servicos" aria-labelledby="serv-t">
    <div class="container">
      <h2 id="serv-t">Três frentes, um objetivo: mais clientes.</h2>
      <div class="services__grid">
        <ul class="tour tour--svc" role="tablist" aria-label="Categorias de serviço">
          {''.join(cat_tab(i, c) for i, c in enumerate(CATS))}
        </ul>
        <div class="services__pane">
        {''.join(cat_panel(i, c) for i, c in enumerate(CATS))}
        </div>
      </div>
    </div>
  </section>

  <section class="work" id="trabalhos" aria-labelledby="work-t">
    <div class="container">
      <h2 id="work-t">Trabalhos recentes.</h2>
      <ol class="work__list">
        {''.join(project(p) for p in PROJECTS)}
      </ol>
    </div>
  </section>

  <section class="agent" id="agente" aria-labelledby="agent-t">
    <div class="container agent__grid">
      <div>
        <h2 id="agent-t">Seu WhatsApp responde enquanto você trabalha.</h2>
        <ul class="tour" role="tablist" aria-label="O que o agente faz">
          {''.join(chat_tab(i, t) for i, t in enumerate(CHATS))}
        </ul>
        <a class="link agent__more" href="/agente-ia/">Ver como o agente funciona</a>
      </div>
      <figure class="pane">
        {''.join(chat_panel(i, t) for i, t in enumerate(CHATS))}
        <figcaption>Conversa ilustrativa de uma barbearia fictícia.</figcaption>
      </figure>
    </div>
  </section>

  <section class="steps" aria-labelledby="steps-t">
    <div class="container">
      <h2 id="steps-t">Do primeiro oi à entrega.</h2>
      <ol class="steps__list">
        <li><h3>Conversa</h3><p>Você conta pelo WhatsApp o que precisa.</p></li>
        <li><h3>Proposta</h3><p>Valor, prazo e mensalidades por escrito.</p></li>
        <li><h3>Criação</h3><p>Com 50% no Pix começamos, e você pede ajustes.</p></li>
        <li><h3>Entrega</h3><p>Arquivos prontos, site no ar ou agente atendendo.</p></li>
      </ol>
    </div>
  </section>

  <section class="quote" id="orcamento" aria-labelledby="quote-t">
    <div class="container quote__grid">
      <div>
        <h2 id="quote-t">Peça seu orçamento.</h2>
        <p class="lead">Preencha em 30 segundos. Abrimos o WhatsApp com sua mensagem pronta para enviar.</p>
        <dl class="terms">
          <div><dt>WhatsApp</dt><dd><a class="big num" href="{wa('Olá, vim pelo site da MPMC ARTS.')}" target="_blank" rel="noopener" data-track="whatsapp" data-service="geral" data-place="orcamento">(35) 9 9868-5089</a></dd></div>
          <div><dt>Instagram</dt><dd><a href="https://www.instagram.com/mpmc.arts/" target="_blank" rel="noopener" data-track="instagram" data-place="orcamento">@mpmc.arts</a></dd></div>
          <div><dt>Onde estamos</dt><dd>Passos MG, com atendimento online para todo o Brasil.</dd></div>
        </dl>
      </div>
      <form class="form" id="lead-form" novalidate>
        <div class="field"><label for="f-nome">Seu nome</label><input id="f-nome" name="nome" autocomplete="name" required maxlength="60"></div>
        <div class="field"><label for="f-neg">Empresa ou negócio</label><input id="f-neg" name="negocio" autocomplete="organization" required maxlength="80"></div>
        <div class="field"><label for="f-tel">Seu WhatsApp</label><input id="f-tel" name="whatsapp" type="tel" inputmode="tel" autocomplete="tel" required maxlength="20" placeholder="(35) 9 0000-0000"></div>
        <div class="field"><label for="f-svc">O que você precisa</label>
          <select id="f-svc" name="servico" required>
            <option value="">Escolha um serviço</option>
            <option>Artes para redes sociais</option>
            <option>Logo e identidade visual</option>
            <option>Cardápio, banner ou material impresso</option>
            <option>Vídeos curtos para Reels</option>
            <option>Site ou landing page</option>
            <option>Agente de IA no WhatsApp</option>
            <option>Edição de fotos ou artes com IA</option>
            <option>Ainda não sei, quero ajuda</option>
          </select></div>
        <div class="field field--wide"><label for="f-msg">Conte em poucas palavras <span class="opt">(opcional)</span></label><textarea id="f-msg" name="mensagem" rows="3" maxlength="400"></textarea></div>
        <p class="form__error" id="f-err" role="alert" hidden></p>
        <button class="btn btn--wide" type="submit">Abrir no WhatsApp</button>
        <p class="form__fine">Nada é enviado sem você tocar em enviar no WhatsApp. Seus dados não ficam guardados neste site.</p>
      </form>
    </div>
  </section>

  <section class="faq" aria-labelledby="faq-t">
    <div class="container faq__grid">
      <h2 id="faq-t">Dúvidas frequentes.</h2>
      <div class="faq__list">
        {''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)}
      </div>
    </div>
  </section>

  <section class="reviews" id="avaliacoes" aria-labelledby="rev-t">
    <div class="container">
      <h2 id="rev-t">O que dizem os clientes.</h2>
      <div class="reviews__list" id="reviews-list"></div>
      <p class="reviews__empty" id="reviews-empty">As avaliações de clientes vão aparecer aqui assim que forem autorizadas. Preferimos esperar a publicar qualquer coisa inventada.</p>
    </div>
  </section>

</main>

<footer class="foot">
  <div class="container">
    <p class="foot__mast">MPMC ARTS</p>
    <div class="foot__row">
      <ul>
        <li><a href="/servicos/">Artes e design</a></li>
        <li><a href="/sites/">Criação de sites</a></li>
        <li><a href="/agente-ia/">Agente de IA</a></li>
        <li><a href="/privacidade/">Privacidade</a></li>
      </ul>
      <p>© 2026 MPMC ARTS, Passos MG. Design que vende.</p>
    </div>
  </div>
</footer>

<dialog class="lightbox" id="lightbox" aria-label="Imagem ampliada">
  <img src="" alt="">
  <button class="btn btn--ghost lightbox__close" type="button">Fechar</button>
</dialog>
</body>
</html>
'''
open(f'{OUT}/index.html', 'w').write(page)
print('ok', len(page))
