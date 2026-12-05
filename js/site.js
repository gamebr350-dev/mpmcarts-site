/* MPMC ARTS: interações do site (sem dependências além do GSAP opcional) */
(() => {
const WA = '5535998685089';
const waLink = t => `https://wa.me/${WA}?text=${encodeURIComponent(t)}`;
const RM = matchMedia('(prefers-reduced-motion:reduce)').matches;
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];

$('#ano').textContent = new Date().getFullYear();

// links do WhatsApp com mensagem por serviço
$$('[data-wa]').forEach(a => a.href = waLink(a.dataset.wa));

// cabeçalho e menu
const hd = $('#hd'), bg = $('#burger');
addEventListener('scroll', () => hd.classList.toggle('sc', scrollY > 30), {passive: true});
const closeMenu = () => {hd.classList.remove('open'); bg.setAttribute('aria-expanded', 'false'); bg.setAttribute('aria-label', 'Abrir menu')};
bg.addEventListener('click', () => {const o = hd.classList.toggle('open'); bg.setAttribute('aria-expanded', o); bg.setAttribute('aria-label', o ? 'Fechar menu' : 'Abrir menu')});
$$('#menu a').forEach(a => a.addEventListener('click', closeMenu));
addEventListener('keydown', e => {if (e.key === 'Escape') closeMenu()});

// abas de categorias
const tabs = $$('.tab'), pill = $('.tabs .pill');
const movePill = t => {pill.style.width = t.offsetWidth + 'px'; pill.style.transform = `translateX(${t.offsetLeft}px)`};
const select = (t, focus) => {
  tabs.forEach(x => {const on = x === t; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1; $('#' + x.getAttribute('aria-controls')).hidden = !on});
  movePill(t); if (focus) t.focus();
  t.scrollIntoView({block: 'nearest', inline: 'center', behavior: RM ? 'auto' : 'smooth'});
  if (window.ScrollTrigger) ScrollTrigger.refresh();
  const p = $('#' + t.getAttribute('aria-controls'));
  if (window.gsap && !RM) gsap.fromTo(p.querySelectorAll('.svc,.intro'), {opacity: 0, y: 24}, {opacity: 1, y: 0, duration: .6, stagger: .06, ease: 'power3.out'});
};
tabs.forEach((t, i) => {
  t.addEventListener('click', () => select(t));
  t.addEventListener('keydown', e => {
    const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
    if (d) {e.preventDefault(); select(tabs[(i + d + tabs.length) % tabs.length], true)}
  });
});
addEventListener('resize', () => movePill($('.tab[aria-selected=true]')));
movePill(tabs[0]);
$$('[data-goto]').forEach(a => a.addEventListener('click', () => select($('#t-' + a.dataset.goto))));
$$('.svc').forEach(c => c.addEventListener('pointermove', e => {const r = c.getBoundingClientRect(); c.style.setProperty('--mx', e.clientX - r.left + 'px'); c.style.setProperty('--my', e.clientY - r.top + 'px')}));

// demonstração do agente de IA (roteiro fixo, exemplo ilustrativo)
const msgs = $('#msgs'), qr = $('#qr'), st = $('#st');
const FLOW = {
  inicio: {bot: 'Olá! Sou o assistente virtual da Barbearia Exemplo. Como posso ajudar?', opts: ['horario', 'agendar', 'preco', 'local']},
  horario: {me: 'Qual o horário de vocês?', bot: 'Atendemos de segunda a sexta, das 9h às 19h, e aos sábados, das 9h às 14h.\nQuer agendar um horário?', opts: ['agendar', 'preco']},
  agendar: {me: 'Quero agendar um corte', bot: 'Claro! Para qual dia você prefere?', opts: ['amanha', 'sabado']},
  amanha: {me: 'Amanhã', bot: 'Amanhã tenho estes horários livres:\n10h, 14h30 e 16h.\nQual fica melhor?', opts: ['h1430', 'h16']},
  sabado: {me: 'Sábado', bot: 'No sábado tenho:\n9h30, 11h e 13h.\nQual fica melhor?', opts: ['h11', 'h13']},
  h1430: {me: '14h30', bot: 'Pronto! Seu horário ficou reservado para amanhã às 14h30. Posso ajudar em algo mais?', opts: ['preco', 'local', 'reiniciar']},
  h16: {me: '16h', bot: 'Pronto! Seu horário ficou reservado para amanhã às 16h. Posso ajudar em algo mais?', opts: ['preco', 'local', 'reiniciar']},
  h11: {me: '11h', bot: 'Pronto! Seu horário ficou reservado para sábado às 11h. Posso ajudar em algo mais?', opts: ['preco', 'local', 'reiniciar']},
  h13: {me: '13h', bot: 'Pronto! Seu horário ficou reservado para sábado às 13h. Posso ajudar em algo mais?', opts: ['preco', 'local', 'reiniciar']},
  preco: {me: 'Quanto custa?', bot: 'Corte: R$ 40\nBarba: R$ 30\nCorte + barba: R$ 60\nAceitamos Pix e cartão. Quer agendar?', opts: ['agendar', 'local']},
  local: {me: 'Onde vocês ficam?', bot: 'Ficamos na Rua Exemplo, 123, Centro. Temos estacionamento na rua.', opts: ['agendar', 'horario', 'reiniciar']},
  reiniciar: {me: 'Começar de novo', reset: true}
};
const LABEL = {horario: 'Qual o horário?', agendar: 'Quero agendar', preco: 'Quanto custa?', local: 'Onde fica?', amanha: 'Amanhã', sabado: 'Sábado', h1430: '14h30', h16: '16h', h11: '11h', h13: '13h', reiniciar: 'Começar de novo'};
const add = (txt, cls) => {const d = document.createElement('div'); d.className = 'm ' + cls; d.textContent = txt; msgs.appendChild(d); msgs.scrollTop = msgs.scrollHeight; return d};
const opts = list => {qr.innerHTML = ''; list.forEach(k => {const b = document.createElement('button'); b.type = 'button'; b.textContent = LABEL[k]; b.onclick = () => step(k); qr.appendChild(b)})};
let busy = false;
const botSay = (txt, list) => {
  busy = true; $$('button', qr).forEach(b => b.disabled = true); st.textContent = 'digitando...';
  const t = add('', 'in typing'); t.innerHTML = '<i></i><i></i><i></i>'; t.setAttribute('aria-label', 'digitando');
  setTimeout(() => {t.remove(); add(txt, 'in'); st.textContent = 'online'; opts(list); busy = false}, RM ? 150 : 900 + Math.min(txt.length * 8, 700));
};
function step(k) {
  if (busy) return; const s = FLOW[k];
  if (s.reset) {msgs.innerHTML = ''; botSay(FLOW.inicio.bot, FLOW.inicio.opts); return}
  add(s.me, 'out'); botSay(s.bot, s.opts);
}
let started = false;
const startChat = () => {if (started) return; started = true; botSay(FLOW.inicio.bot, FLOW.inicio.opts)};
if ('IntersectionObserver' in window) new IntersectionObserver((e, o) => {if (e[0].isIntersecting) {startChat(); o.disconnect()}}, {threshold: .3}).observe(msgs);
else startChat();

// portfólio por categoria
const PF = [
  ['ring-1', 'produto', 'Ring Light', 'Campanha de produto: apresentação'],
  ['fone-som', 'produto', 'Fone de ouvido', 'Campanha de produto: qualidade de som'],
  ['design-que-vende', 'anuncio', 'Design que vende', 'Anúncio de serviço para o Instagram'],
  ['id-logo', 'identidade', 'Identidade MPMC', 'Logotipo e conceito da marca'],
  ['ring-bateria', 'produto', 'Ring Light', 'Campanha de produto: bateria'],
  ['fone-mic', 'produto', 'Fone de ouvido', 'Campanha de produto: microfone'],
  ['sem-vendas', 'anuncio', 'Sem vendas?', 'Anúncio com chamada direta'],
  ['id-applications', 'identidade', 'Identidade MPMC', 'Aplicações da marca'],
  ['site-mpmc', 'site', 'mpmcarts.com.br', 'Este site: 3D, animações e WhatsApp integrado'],
  ['ring-utilidade', 'produto', 'Ring Light', 'Campanha de produto: possibilidades'],
  ['fone-versatil', 'produto', 'Fone de ouvido', 'Campanha de produto: versatilidade'],
  ['antes-depois', 'anuncio', 'Antes e depois', 'Anúncio comparativo'],
  ['id-social', 'identidade', 'Identidade MPMC', 'Padrão para redes sociais'],
  ['ring-slots', 'produto', 'Ring Light', 'Campanha de produto: recursos'],
  ['fone-1', 'produto', 'Fone de ouvido', 'Campanha de produto: destaque'],
  ['luxury', 'anuncio', 'Linha premium', 'Anúncio de produto'],
  ['id-advertising', 'identidade', 'Identidade MPMC', 'Peças de publicidade']
];
const pf = $('#pf');
pf.innerHTML = PF.map(([f, c, t, d]) => `<figure data-c="${c}" tabindex="0" role="button" aria-label="Ampliar: ${t}, ${d}"><div class="im"><img src="img/${f}.webp" alt="${t}: ${d}" width="900" height="900" loading="lazy" decoding="async"></div><figcaption><b>${t}</b><span>${d}</span></figcaption></figure>`).join('')
  + `<figure class="slot" data-c="all"><div><b>Seu projeto pode estar aqui</b><p>Novos trabalhos entram nesta galeria assim que são entregues.</p><a class="btn btn-p" href="${waLink('Olá! Vim pelo site e quero ser um dos primeiros clientes da MPMC ARTS.')}" target="_blank" rel="noopener">Quero ser o próximo</a></div></figure>`;
$$('.filters button').forEach(b => b.addEventListener('click', () => {
  $$('.filters button').forEach(x => x.setAttribute('aria-pressed', x === b));
  const f = b.dataset.f;
  $$('figure', pf).forEach(fg => fg.classList.toggle('hide', !(f === 'all' || fg.dataset.c === f || fg.dataset.c === 'all')));
  if (window.gsap && !RM) gsap.fromTo($$('figure:not(.hide)', pf), {opacity: 0, scale: .96}, {opacity: 1, scale: 1, duration: .45, stagger: .03, ease: 'power2.out'});
  if (window.ScrollTrigger) ScrollTrigger.refresh();
}));
const lb = $('#lb'), lbi = $('#lbi'), lbp = $('#lbp');
const openLb = fg => {const im = $('img', fg); lbi.src = im.src; lbi.alt = im.alt; lbp.textContent = im.alt; if (lb.showModal) lb.showModal(); else window.open(im.src)};
$$('figure:not(.slot)', pf).forEach(fg => {fg.addEventListener('click', () => openLb(fg)); fg.addEventListener('keydown', e => {if (e.key === 'Enter' || e.key === ' ') {e.preventDefault(); openLb(fg)}})});
$('#lbx').onclick = () => lb.close();
lb.addEventListener('click', e => {if (e.target === lb) lb.close()});

// formulário de orçamento: abre o WhatsApp com a mensagem pronta
$('#qf').addEventListener('submit', e => {
  e.preventDefault();
  const f = e.target, nome = f.nome.value.trim(), serv = f.servico.value;
  f.nome.parentNode.classList.toggle('bad', !nome);
  f.servico.parentNode.classList.toggle('bad', !serv);
  if (!nome) return f.nome.focus();
  if (!serv) return f.servico.focus();
  let t = `Olá! Vim pelo site da MPMC ARTS.\nNome: ${nome}`;
  if (f.negocio.value.trim()) t += `\nNegócio: ${f.negocio.value.trim()}`;
  t += `\nServiço: ${serv}`;
  if (f.mensagem.value.trim()) t += `\nO que preciso: ${f.mensagem.value.trim()}`;
  window.open(waLink(t), '_blank', 'noopener');
});
$$('#qf input,#qf select').forEach(i => i.addEventListener('input', () => i.parentNode.classList.remove('bad')));

// avaliações: só avaliações reais, autorizadas pelo cliente.
// Para publicar, adicione um item: {nome:'Nome do cliente', negocio:'Negócio, cidade', nota:5, texto:'Depoimento'}
const AVALIACOES = [];
const rv = $('#revs');
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
if (AVALIACOES.length) {
  rv.className = 'revs';
  rv.innerHTML = AVALIACOES.map(a => ({...a, nota: Math.max(1, Math.min(5, Math.round(Number(a.nota) || 5)))})).map(a => `<article class="rev"><div class="stars" aria-label="Nota ${a.nota} de 5">${'★'.repeat(a.nota)}${'☆'.repeat(5 - a.nota)}</div><blockquote>${esc(a.texto)}</blockquote><cite>${esc(a.nome)}<span>${esc(a.negocio)}</span></cite></article>`).join('');
} else {
  rv.innerHTML = `<div class="rev-empty"><div class="ic"><svg viewBox="0 0 24 24"><path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/></svg></div><div><h3>Esta área está sendo preparada.</h3><p>Estamos atendendo os primeiros clientes. As avaliações aparecem aqui assim que forem enviadas e autorizadas por eles.</p></div><a class="btn btn-g" href="${waLink('Olá! Sou cliente da MPMC ARTS e quero deixar minha avaliação.')}" target="_blank" rel="noopener">Já é cliente? Avalie</a></div>`;
}

// animações
const showAll = () => $$('.rv').forEach(e => {e.style.opacity = 1; e.style.transform = 'none'});
const steps = $$('.step');
if (!window.gsap) {showAll(); if (steps[0]) {steps[0].style.opacity = 1; steps[0].style.visibility = 'visible'} return}
gsap.registerPlugin(ScrollTrigger);
if (!RM) {
  gsap.from('.hero h1 .ln>span', {yPercent: 110, duration: 1.2, ease: 'expo.out', stagger: .12, delay: .15});
  gsap.from('.hsub', {opacity: 0, y: 20, duration: 1, ease: 'power3.out', stagger: .12, delay: .7});
  ScrollTrigger.batch('.rv', {start: 'top 90%', once: true, onEnter: b => gsap.to(b, {opacity: 1, y: 0, duration: .9, ease: 'power3.out', stagger: .08})});
} else showAll();
const bars = $$('.prog i');
gsap.set(steps[0], {autoAlpha: 1});
const tl = gsap.timeline({scrollTrigger: {trigger: '#marca', start: 'top top', end: '+=240%', pin: true, scrub: .8, onUpdate: s => {window.__mk = s.progress}}});
steps.forEach((s, i) => {
  if (i > 0) tl.fromTo(s, {autoAlpha: 0, y: 40}, {autoAlpha: 1, y: 0, duration: .35}, i);
  tl.fromTo(bars[i], {scaleX: 0}, {scaleX: 1, duration: 1, ease: 'none'}, i);
  if (i < steps.length - 1) tl.to(s, {autoAlpha: 0, y: -40, duration: .35}, i + .65);
});
addEventListener('load', () => ScrollTrigger.refresh());
})();
