"""Telas dos 3 aplicativos conceituais (marcas fictícias) usadas no site e nos mockups.
Cada app tem 3 telas: inicial, principal e funcionalidade. Valores e nomes são ilustrativos."""

I = {
    'home': '<path d="M4 11.5 12 5l8 6.5V20a1 1 0 0 1-1 1h-5v-6h-4v6H5a1 1 0 0 1-1-1z"/>',
    'cal': '<rect x="4" y="5.5" width="16" height="15" rx="3"/><path d="M8 3.5v4M16 3.5v4M4 10h16"/>',
    'user': '<circle cx="12" cy="8.5" r="3.8"/><path d="M4.5 20.5c1.2-4 4-5.6 7.5-5.6s6.3 1.6 7.5 5.6"/>',
    'clock': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    'bag': '<path d="M5 8h14l-1.2 12.2a1 1 0 0 1-1 .8H7.2a1 1 0 0 1-1-.8z"/><path d="M9 10V7a3 3 0 0 1 6 0v3"/>',
    'heart': '<path d="M12 20s-7.5-4.4-7.5-10A4.2 4.2 0 0 1 12 7.6 4.2 4.2 0 0 1 19.5 10c0 5.6-7.5 10-7.5 10z"/>',
    'search': '<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/>',
    'star': '<path d="m12 4 2.4 5 5.4.6-4 3.7 1.1 5.4L12 16l-4.9 2.7 1.1-5.4-4-3.7 5.4-.6z"/>',
    'bell': '<path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 2h-15z"/><path d="M10 20.5a2 2 0 0 0 4 0"/>',
    'check': '<path d="m5.5 12.5 4 4 9-9"/>',
    'back': '<path d="M14.5 5.5 8 12l6.5 6.5"/>',
    'plus': '<path d="M12 5v14M5 12h14"/>',
    'minus': '<path d="M5 12h14"/>',
    'pin': '<path d="M12 21s-6.5-6.2-6.5-11a6.5 6.5 0 0 1 13 0c0 4.8-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
    'gift': '<rect x="4" y="9" width="16" height="11" rx="1.5"/><path d="M12 9v11M4 13h16M12 9c-2-4-6-3-5 0M12 9c2-4 6-3 5 0"/>',
    'grid': '<rect x="4.5" y="4.5" width="6" height="6" rx="1.5"/><rect x="13.5" y="4.5" width="6" height="6" rx="1.5"/><rect x="4.5" y="13.5" width="6" height="6" rx="1.5"/><rect x="13.5" y="13.5" width="6" height="6" rx="1.5"/>',
}


def ic(name, cls=''):
    return f'<svg class="i {cls}" viewBox="0 0 24 24" aria-hidden="true">{I[name]}</svg>'


def status(dark=True):
    return ('<div class="st"><span>9:41</span><span class="st-r"><i class="sig"></i><i class="bat"></i></span></div>')


def tabbar(app, active, items):
    out = '<nav class="tb">'
    for n, (icon, label, target) in enumerate(items):
        on = ' on' if n == active else ''
        out += f'<button type="button" class="tb-b{on}" data-go="{target}" tabindex="-1">{ic(icon)}<span>{label}</span></button>'
    return out + '</nav>'


def navalha(img):
    tabs = [('home', 'Início', '2'), ('cal', 'Agendar', '3'), ('clock', 'Histórico', '3'), ('user', 'Perfil', '2')]
    s1 = f'''<div class="scr s1" data-screen="1">{status()}
<div class="nv-hero"><img src="{img}/app-barber-shop.webp" alt="" loading="lazy"></div>
<div class="nv-in">
 <div class="nv-logo"><svg viewBox="0 0 60 60" aria-hidden="true"><circle cx="30" cy="30" r="28" fill="none" stroke="currentColor" stroke-width="2"/><path d="M14 40 L40 14 L46 20 L20 46 Z" fill="#ece5d8"/><path d="M40 14 L46 20 L50 12 Z" fill="currentColor"/></svg><b>Navalha Norte</b><span>barbearia</span></div>
 <p class="h4">Seu horário,<br><em>sem fila.</em></p>
 <p>Escolha o barbeiro e o horário em menos de um minuto.</p>
 <button type="button" class="nv-btn" data-go="3" tabindex="-1">Agendar agora</button>
 <button type="button" class="nv-ghost" data-go="2" tabindex="-1">Já tenho conta</button>
</div></div>'''
    s2 = f'''<div class="scr s2" data-screen="2">{status()}
<div class="pad"><div class="nv-top"><div><small>Boa tarde,</small><b>Rafael</b></div><span class="av">RM</span></div>
<div class="nv-next"><small>Próximo horário</small><b>Sáb, 21 · 15h30</b><span>Corte + barba com Diego</span><div class="nv-next-a"><button type="button" data-go="3" tabindex="-1">Remarcar</button><span>{ic('bell')} Lembrete 1h antes</span></div></div>
<p class="h5">Serviços</p>
<ul class="nv-svc">
 <li><span><b>Corte</b><small>40 min</small></span><em>R$ 45</em></li>
 <li><span><b>Corte + barba</b><small>60 min</small></span><em>R$ 70</em></li>
 <li><span><b>Barboterapia</b><small>30 min</small></span><em>R$ 40</em></li>
 <li><span><b>Pigmentação</b><small>30 min</small></span><em>R$ 35</em></li>
</ul></div>{tabbar('nv', 0, tabs)}</div>'''
    times = ['9h00', '9h40', '10h20', '11h00', '13h30', '14h10', '14h50', '15h30', '16h10', '16h50', '17h30', '18h10']
    off = {1, 4, 9}
    tg = ''.join(f'<span class="{"x" if i in off else ("on" if t == "15h30" else "")}">{t}</span>' for i, t in enumerate(times))
    days = [('Qui', '19'), ('Sex', '20'), ('Sáb', '21'), ('Dom', '22'), ('Ter', '24')]
    dg = ''.join(f'<span class="{"on" if d == "21" else ""}"><small>{w}</small><b>{d}</b></span>' for w, d in days)
    s3 = f'''<div class="scr s3" data-screen="3">{status()}
<div class="pad"><div class="nv-bar"><button type="button" data-go="2" tabindex="-1" aria-label="Voltar">{ic('back')}</button><b>Agendar</b><span></span></div>
<p class="h5">Barbeiro</p>
<div class="nv-barb"><span class="on"><i>DG</i>Diego</span><span><i>LS</i>Lucas</span><span><i>TH</i>Thiago</span></div>
<p class="h5">Dia</p><div class="nv-days">{dg}</div>
<p class="h5">Horário</p><div class="nv-times">{tg}</div>
<label class="nv-rem"><span>{ic('bell')} Lembrar 1h antes</span><i class="sw on"></i></label>
<button type="button" class="nv-btn" data-go="2" tabindex="-1">Confirmar sáb, 15h30</button>
</div>{tabbar('nv', 1, tabs)}</div>'''
    return s1 + s2 + s3


def brasa(img):
    tabs = [('home', 'Cardápio', '2'), ('search', 'Buscar', '2'), ('bag', 'Pedido', '3'), ('gift', 'Fidelidade', '3')]
    s1 = f'''<div class="scr s1" data-screen="1">{status()}
<div class="br-hero"><img src="{img}/app-burger-dark.webp" alt="" loading="lazy"></div>
<div class="br-in"><div class="br-logo"><svg viewBox="0 0 48 48" aria-hidden="true"><path d="M24 4c3 8 12 11 12 22a12 12 0 0 1-24 0c0-6 3-9 6-12 0 5 2 7 4 8-1-7 0-12 2-18z" fill="currentColor"/></svg>BRASA 77</div>
<p class="h4">Peça em<br><span>3 toques.</span></p>
<p>Cardápio, pedido e fidelidade num lugar só.</p>
<button type="button" class="br-btn" data-go="2" tabindex="-1">Ver cardápio</button></div></div>'''
    items = [('app-burger-wood.webp', 'Smash duplo', 'Dois blends de 90 g, cheddar', 'R$ 32,90'),
             ('app-pizza.webp', 'Pizza da casa', 'Massa de longa fermentação', 'R$ 54,00'),
             ('app-bowl.webp', 'Bowl verde', 'Grão-de-bico, abacate e legumes', 'R$ 29,90')]
    li = ''.join(f'<li><img src="{img}/{f}" alt="" loading="lazy" width="72" height="72"><span><b>{n}</b><small>{d}</small><em>{p}</em></span><button type="button" data-go="3" tabindex="-1" aria-label="Adicionar">{ic("plus")}</button></li>' for f, n, d, p in items)
    s2 = f'''<div class="scr s2" data-screen="2">{status()}
<div class="pad"><div class="br-top"><span>{ic('pin')} Entregar em <b>Centro</b></span><span class="br-bag">{ic('bag')}<i>2</i></span></div>
<div class="br-search">{ic('search')} Buscar no cardápio</div>
<div class="br-promo"><div><small>Quinta do smash</small><b>Combo com batata</b><em>R$ 34,90</em></div><img src="{img}/app-burger-dark.webp" alt="" width="150" height="150"></div>
<div class="br-chips"><span class="on">Lanches</span><span>Pizzas</span><span>Saudável</span><span>Bebidas</span></div>
<ul class="br-list">{li}</ul></div>{tabbar('br', 0, tabs)}</div>'''
    stamps = ''.join(f'<i class="{"on" if n < 7 else ""}"></i>' for n in range(10))
    s3 = f'''<div class="scr s3" data-screen="3">{status()}
<div class="pad"><div class="br-bar"><button type="button" data-go="2" tabindex="-1" aria-label="Voltar">{ic('back')}</button><b>Seu pedido</b><span>#0482</span></div>
<div class="br-track"><small>Previsão: 19h40</small>
 <ol><li class="ok"><i>{ic('check')}</i><span><b>Pedido recebido</b><small>19h02</small></span></li>
 <li class="now"><i></i><span><b>Na chapa</b><small>agora</small></span></li>
 <li><i></i><span><b>Saiu para entrega</b><small>em breve</small></span></li></ol></div>
<div class="br-fid"><div><small>Cartão fidelidade</small><b>7 de 10 carimbos</b><span>Faltam 3 para um smash grátis</span></div><div class="br-st">{stamps}</div></div>
<div class="br-note">Acompanhamento do pedido depende da integração com o sistema da loja.</div>
</div>{tabbar('br', 2, tabs)}</div>'''
    return s1 + s2 + s3


def vertice(img):
    tabs = [('home', 'Início', '2'), ('grid', 'Categorias', '2'), ('heart', 'Favoritos', '3'), ('user', 'Conta', '1')]
    s1 = f'''<div class="scr s1" data-screen="1">{status()}
<div class="vt-hero"><img src="{img}/app-fashion-yellow.webp" alt="" loading="lazy"></div>
<div class="vt-in"><div class="vt-logo">VÉRTICE<span>.</span></div>
<p class="h4">Coleção<br>Sol 27</p>
<p>Crie sua conta e ganhe 20% na primeira compra pelo app.</p>
<button type="button" class="vt-btn" data-go="2" tabindex="-1">Criar conta</button>
<button type="button" class="vt-ghost" data-go="2" tabindex="-1">Entrar</button></div></div>'''
    prods = [('50% 18%', 1.9, 'Moletom Sol', 'R$ 189,90', True), ('50% 78%', 1.9, 'Calça jogger', 'R$ 159,90', False),
             ('22% 55%', 1.7, 'Camisa linho', 'R$ 139,90', False), ('70% 55%', 1.7, 'Básica off', 'R$ 79,90', True)]
    gl = ''
    for n, (pos, zoom, name, price, fav) in enumerate(prods):
        src = 'app-fashion-yellow.webp' if n < 2 else 'app-rack.webp'
        gl += f'<li><div class="vt-img"><img class="vz{n}" src="{img}/{src}" alt="" loading="lazy"><button type="button" class="vt-fav{" on" if fav else ""}" data-go="3" tabindex="-1" aria-label="Favoritar">{ic("heart")}</button></div><b>{name}</b><small>{price}</small></li>'
    s2 = f'''<div class="scr s2" data-screen="2">{status()}
<div class="pad"><div class="vt-top"><div class="vt-logo">VÉRTICE<span>.</span></div><span>{ic('search')}{ic('bag')}</span></div>
<div class="vt-off"><b>20% off</b><span>na primeira compra pelo app</span></div>
<div class="vt-chips"><span class="on">Novidades</span><span>Moletons</span><span>Calças</span><span>Tênis</span></div>
<ul class="vt-grid">{gl}</ul></div>{tabbar('vt', 0, tabs)}</div>'''
    sizes = ''.join(f'<span class="{"on" if s == "M" else ""}">{s}</span>' for s in ['P', 'M', 'G', 'GG'])
    s3 = f'''<div class="scr s3" data-screen="3">{status()}
<div class="vt-pimg"><img src="{img}/app-fashion-yellow.webp" alt="" loading="lazy"><button type="button" data-go="2" tabindex="-1" aria-label="Voltar">{ic('back')}</button><button type="button" class="vt-fav on" tabindex="-1" aria-label="Favoritado">{ic('heart')}</button></div>
<div class="pad vt-det"><small>Coleção Sol 27</small><p class="h4">Conjunto moletom Sol</p>
<div class="vt-price"><b>R$ 289,90</b><s>R$ 329,90</s></div>
<p class="h5">Tamanho</p><div class="vt-sizes">{sizes}</div>
<p class="h5">Cor</p><div class="vt-colors"><i class="c1 on"></i><i class="c2"></i><i class="c3"></i><i class="c4"></i></div>
<button type="button" class="vt-btn" data-go="2" tabindex="-1">Adicionar à sacola</button></div>
</div>'''
    return s1 + s2 + s3


APPS = [
    dict(id='navalha', name='Navalha Norte', seg='Barbearia', fn=navalha,
         line='Agendamento com escolha de barbeiro, horários livres e lembrete.',
         screens=['Boas-vindas', 'Início do cliente', 'Agendamento']),
    dict(id='brasa', name='Brasa 77', seg='Restaurante e lanchonete', fn=brasa,
         line='Cardápio com fotos, pedido, acompanhamento e cartão fidelidade.',
         screens=['Boas-vindas', 'Cardápio', 'Pedido e fidelidade']),
    dict(id='vertice', name='Vértice', seg='Loja de roupas', fn=vertice,
         line='Vitrine por categoria, favoritos, cadastro e ofertas do app.',
         screens=['Cadastro', 'Vitrine', 'Produto']),
]


def phone(app, img, screen='1', label=None):
    lab = label or f"Protótipo do aplicativo conceitual {app['name']}"
    return (f'<div class="phone" data-app="{app["id"]}" data-current="{screen}" role="group" aria-label="{lab}">'
            f'<div class="phone-fit"><div class="phone-shell"><div class="phone-island"></div>'
            f'<div class="app app-{app["id"]}">{app["fn"](img)}</div></div></div></div>')
