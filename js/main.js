/* MPMC ARTS v5: menu, ano, mesa de trabalhos, sub-navegação e demonstração do agente. Sem dependências. */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var me = document.currentScript, base = me ? me.src.replace(/js\/main\.js.*$/, '') : '/';
  var fine = window.matchMedia('(pointer: fine)').matches;

  // Logo 3D (Three.js), carregado só quando a área aparece na tela
  var gl = document.querySelectorAll('[data-3d]');
  if (gl.length && 'IntersectionObserver' in window) {
    var glo = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) {
        if (!en.isIntersecting) return;
        glo.unobserve(en.target);
        import(base + 'js/3d/logo3d.js').then(function (m) { m.mount(en.target, base); }).catch(function () {});
      });
    }, { rootMargin: '300px' });
    gl.forEach(function (el) { glo.observe(el); });
  }

  // Inclinação 3D que segue o ponteiro (cartões e mockups)
  if (fine && !reduce) {
    document.querySelectorAll('[data-tilt]').forEach(function (el) {
      var max = parseFloat(el.getAttribute('data-tilt')) || 6;
      el.addEventListener('pointermove', function (e) {
        var r = el.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
        el.style.setProperty('--ry', (x * max).toFixed(2) + 'deg');
        el.style.setProperty('--rx', (-y * max).toFixed(2) + 'deg');
      });
      el.addEventListener('pointerleave', function () { el.style.setProperty('--ry', '0deg'); el.style.setProperty('--rx', '0deg'); });
    });
  }

  // Menu do celular
  var tog = document.querySelector('.mtog'), menu = document.getElementById('menu');
  if (tog && menu) {
    tog.addEventListener('click', function () {
      var open = menu.classList.toggle('open');
      tog.setAttribute('aria-expanded', open ? 'true' : 'false');
      tog.setAttribute('aria-label', open ? 'Fechar menu' : 'Abrir menu');
    });
    menu.addEventListener('click', function (e) { if (e.target.tagName === 'A') menu.classList.remove('open'); });
  }

  // Ano no rodapé
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // Mesa de trabalhos: leve paralaxe com o ponteiro
  var desk = document.querySelector('[data-desk]');
  if (desk && !reduce && fine) {
    window.addEventListener('pointermove', function (e) {
      var x = (e.clientX / window.innerWidth - .5) * 2, y = (e.clientY / window.innerHeight - .5) * 2;
      desk.style.setProperty('--mx', x.toFixed(3));
      desk.style.setProperty('--my', y.toFixed(3));
    }, { passive: true });
  }

  // Sub-navegação de serviços: marca a seção visível
  var links = document.querySelectorAll('.subnav a');
  if (links.length && 'IntersectionObserver' in window) {
    var map = {};
    links.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var io = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) {
        if (en.isIntersecting && map[en.target.id]) {
          links.forEach(function (a) { a.classList.remove('on'); });
          var a = map[en.target.id]; a.classList.add('on');
          a.scrollIntoView({ block: 'nearest', inline: 'center', behavior: reduce ? 'auto' : 'smooth' });
        }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    Object.keys(map).forEach(function (id) { var s = document.getElementById(id); if (s) io.observe(s); });
  }

  // Demonstração do agente de IA (conversa roteirizada)
  var chat = document.querySelector('[data-chat]');
  if (chat) {
    var status = document.querySelector('[data-status]');
    var script = [
      ['in', 'Boa noite! Ainda dá pra marcar corte pra amanhã?', '23:47'],
      ['out', 'Boa noite! 😊 Dá sim. Amanhã temos horário às 9h, 10h30 e 14h. Qual fica melhor pra você?', '23:47'],
      ['in', '10h30. Quanto tá o corte com barba?', '23:48'],
      ['out', 'Corte + barba sai R$ 55, e aceitamos Pix, débito e crédito. Posso reservar 10h30 no seu nome?', '23:48'],
      ['in', 'Pode, é Lucas', '23:48'],
      ['out', 'Prontinho, Lucas! ✂️ Corte + barba amanhã às 10h30. Ficamos na Rua das Palmeiras, 120. Até amanhã!', '23:49']
    ];
    var el = function (cls, html) { var d = document.createElement('div'); d.className = 'msg ' + cls; d.innerHTML = html; return d; };
    var esc = function (s) { return s.replace(/[&<>]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]; }); };
    var run = function () {
      chat.innerHTML = '';
      var i = 0;
      var next = function () {
        if (i >= script.length) { setTimeout(run, 6000); return; }
        var m = script[i++];
        var add = function () {
          chat.appendChild(el(m[0], esc(m[1]) + '<time>' + m[2] + '</time>'));
          while (chat.children.length > 7) chat.removeChild(chat.firstChild);
          setTimeout(next, m[0] === 'in' ? 900 : 1700);
        };
        if (m[0] === 'out' && !reduce) {
          var t = el('out typing', '<i></i><i></i><i></i>');
          chat.appendChild(t); if (status) status.textContent = 'digitando...';
          setTimeout(function () { chat.removeChild(t); if (status) status.textContent = 'online'; add(); }, 1100);
        } else add();
      };
      next();
    };
    if (reduce) {
      script.forEach(function (m) { chat.appendChild(el(m[0], esc(m[1]) + '<time>' + m[2] + '</time>')); });
    } else if ('IntersectionObserver' in window) {
      var started = false;
      new IntersectionObserver(function (e, o) { if (e[0].isIntersecting && !started) { started = true; o.disconnect(); run(); } }, { threshold: .3 }).observe(chat);
    } else run();
  }
})();
