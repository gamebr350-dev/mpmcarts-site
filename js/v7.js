/* MPMC ARTS v7: menu, vitrine por segmento, seletor de soluções, portfólio filtrável, protótipos de app,
   formulário que abre o WhatsApp, avaliações e figuras Hairline. Sem dependências externas. */
document.documentElement.classList.add('js');
(function () {
  'use strict';
  var WA = '5535998685089';
  var SELF = (document.currentScript && document.currentScript.src) || '/js/v7.js';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Avaliações reais: adicione objetos { texto, nome, negocio } somente com autorização de quem escreveu. */
  var AVALIACOES = [];

  window.dataLayer = window.dataLayer || [];
  function track(name, data) {
    var ev = Object.assign({ event: name, pagina: location.pathname }, data || {});
    window.dataLayer.push(ev);
    if (typeof window.gtag === 'function') window.gtag('event', name, data || {});
  }
  var params = new URLSearchParams(location.search);
  var origem = params.get('utm_source') || params.get('origem') || '';

  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function press(group, btn) { group.forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); }); }

  document.addEventListener('DOMContentLoaded', function () {
    document.addEventListener('click', function (e) {
      var a = e.target.closest('[data-track]');
      if (a) track('clique_' + a.dataset.track, { servico: a.dataset.service || '', posicao: a.dataset.place || '' });
    });

    /* Menu no celular */
    var navEl = $('[data-nav]'), menuBtn = $('[data-menu]');
    if (menuBtn) {
      menuBtn.addEventListener('click', function () {
        var open = navEl.classList.toggle('is-open');
        menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
      $$('#menu a').forEach(function (a) { a.addEventListener('click', function () { navEl.classList.remove('is-open'); menuBtn.setAttribute('aria-expanded', 'false'); }); });
      document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && navEl.classList.contains('is-open')) { navEl.classList.remove('is-open'); menuBtn.setAttribute('aria-expanded', 'false'); menuBtn.focus(); } });
    }

    /* Navegação dentro dos celulares: botões com data-go trocam a tela */
    document.addEventListener('click', function (e) {
      var go = e.target.closest('.phone [data-go]');
      if (!go) return;
      var ph = go.closest('.phone');
      setScreen(ph, go.dataset.go);
    });
    function setScreen(ph, n) {
      ph.dataset.current = n;
      var demo = ph.closest('[data-appdemo]');
      if (demo) press($$('[data-screen-go]', demo), $('[data-screen-go="' + n + '"]', demo));
    }

    /* Vitrine do topo: escolher o segmento */
    var stage = $('[data-stage]');
    var segBtns = $$('[data-seg]');
    segBtns.forEach(function (b) {
      b.addEventListener('click', function () {
        if (b.getAttribute('aria-pressed') === 'true') return;
        press(segBtns, b);
        track('vitrine_segmento', { segmento: b.dataset.seg });
        var show = function () {
          $$('[data-seg-panel]', stage).forEach(function (p) { p.hidden = p.dataset.segPanel !== b.dataset.seg; });
          stage.classList.remove('is-swapping');
        };
        if (reduce) { show(); return; }
        stage.classList.add('is-swapping');
        setTimeout(show, 260);
      });
    });

    /* Abas acessíveis (seletor de soluções) */
    $$('[role="tablist"]').forEach(function (list) {
      var tabs = $$('[role="tab"]', list);
      function select(tab, focus) {
        tabs.forEach(function (t) {
          var on = t === tab;
          t.setAttribute('aria-selected', on ? 'true' : 'false');
          t.tabIndex = on ? 0 : -1;
          document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
        });
        if (focus) tab.focus({ preventScroll: true });
        loadFigures();
      }
      tabs.forEach(function (t, i) {
        t.addEventListener('click', function () { select(t); track('seletor_segmento', { segmento: t.textContent.trim() }); });
        t.addEventListener('keydown', function (e) {
          var d = (e.key === 'ArrowDown' || e.key === 'ArrowRight') ? 1 : (e.key === 'ArrowUp' || e.key === 'ArrowLeft') ? -1 : 0;
          if (!d) return;
          e.preventDefault();
          select(tabs[(i + d + tabs.length) % tabs.length], true);
        });
      });
    });

    /* Portfólio: filtro */
    $$('[data-works]').forEach(function (list) {
      var bar = list.parentNode.querySelector('.filters');
      if (!bar) return;
      var btns = $$('[data-filter]', bar);
      btns.forEach(function (b) {
        b.addEventListener('click', function () {
          press(btns, b);
          var f = b.dataset.filter;
          $$('.work', list).forEach(function (w) { w.hidden = !(f === 'todos' || w.dataset.cat === f); });
          track('portfolio_filtro', { filtro: f });
        });
      });
    });

    /* Portfólio: detalhes do projeto */
    var dataEl = $('#works-data'), dlg = $('#pdlg');
    if (dataEl && dlg) {
      var WORKS = JSON.parse(dataEl.textContent);
      var lastBtn = null;
      document.addEventListener('click', function (e) {
        var b = e.target.closest('[data-work]');
        if (!b) return;
        var w = WORKS[b.dataset.work];
        if (!w) return;
        lastBtn = b;
        $('[data-name]', dlg).textContent = w.name;
        $('[data-cat]', dlg).textContent = w.cat;
        $('[data-badge]', dlg).textContent = w.badge;
        $('[data-prob]', dlg).textContent = w.prob;
        $('[data-sol]', dlg).textContent = w.sol;
        var gal = $('[data-gal]', dlg);
        gal.textContent = '';
        if (w.video) {
          var v = document.createElement('video');
          v.src = w.video.src; v.poster = w.video.poster || ''; v.controls = true; v.muted = !w.video.sound; v.playsInline = true; v.loop = true; v.preload = 'metadata';
          v.setAttribute('aria-label', w.video.label || w.name);
          if (w.video.vertical) v.className = 'is-vertical';
          gal.appendChild(v);
        }
        w.imgs.forEach(function (im) {
          var i = document.createElement('img');
          i.src = im.src; i.alt = im.alt; i.loading = 'lazy'; i.decoding = 'async';
          gal.appendChild(i);
        });
        var link = $('[data-link]', dlg);
        if (w.link) { link.href = w.link[0]; link.textContent = w.link[1]; link.hidden = false; } else { link.hidden = true; }
        dlg.showModal();
        track('portfolio_abrir', { projeto: b.dataset.work });
      });
      $('[data-close]', dlg).addEventListener('click', function () { dlg.close(); });
      $('[data-close-go]', dlg).addEventListener('click', function () { dlg.close(); });
      dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
      dlg.addEventListener('close', function () { var v = $('video', dlg); if (v) v.pause(); if (lastBtn) lastBtn.focus({ preventScroll: true }); });
    }

    /* Protótipos de app */
    $$('[data-appdemo]').forEach(function (demo) {
      var names = JSON.parse(demo.dataset.screenNames || '{}');
      var picks = $$('[data-app-pick]', demo);
      var phones = $$('.phone', demo);
      var scr = $$('[data-screen-go]', demo);
      function current() { return phones.filter(function (p) { return !p.hidden; })[0]; }
      picks.forEach(function (b) {
        b.addEventListener('click', function () {
          press(picks, b);
          phones.forEach(function (p) { p.hidden = p.dataset.app !== b.dataset.appPick; });
          var ph = current();
          (names[b.dataset.appPick] || []).forEach(function (n, i) { if (scr[i]) $('[data-screen-name]', scr[i]).textContent = n; });
          setScreen(ph, '1');
          track('app_demo', { app: b.dataset.appPick });
        });
      });
      scr.forEach(function (b) {
        b.addEventListener('click', function () { setScreen(current(), b.dataset.screenGo); });
      });
    });

    /* Formulário: valida, monta a mensagem e abre o WhatsApp. Nada é enviado a servidor. */
    var form = document.getElementById('lead-form');
    if (form) {
      var err = document.getElementById('f-err');
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        var f = form.elements, bad = [];
        ['nome', 'negocio', 'whatsapp', 'servico'].forEach(function (n) {
          var v = (f[n].value || '').trim();
          var ok = n === 'whatsapp' ? v.replace(/\D/g, '').length >= 10 : v.length > 1;
          f[n].setAttribute('aria-invalid', ok ? 'false' : 'true');
          if (!ok) bad.push(f[n]);
        });
        if (bad.length) {
          err.textContent = bad.length === 1 && bad[0].name === 'whatsapp' ? 'Confira o WhatsApp: use DDD e número, por exemplo (35) 9 0000-0000.' : 'Preencha os campos destacados para montarmos sua mensagem.';
          err.hidden = false;
          bad[0].focus();
          return;
        }
        err.hidden = true;
        var linhas = ['Olá! Quero um orçamento.', 'Nome: ' + f.nome.value.trim(), 'Empresa: ' + f.negocio.value.trim(), 'WhatsApp: ' + f.whatsapp.value.trim(), 'Serviço: ' + f.servico.value];
        var msg = f.mensagem.value.trim();
        if (msg) linhas.push('Necessidade: ' + msg);
        linhas.push('(enviado pelo site' + (origem ? ', origem ' + origem.slice(0, 30) : '') + ')');
        track('formulario_envio', { servico: f.servico.value, origem: origem });
        window.open('https://wa.me/' + WA + '?text=' + encodeURIComponent(linhas.join('\n')), '_blank', 'noopener');
      });
      form.addEventListener('input', function (e) { if (e.target.getAttribute('aria-invalid') === 'true') e.target.setAttribute('aria-invalid', 'false'); });
    }

    /* Avaliações */
    var list = document.getElementById('reviews-list');
    if (list && AVALIACOES.length) {
      AVALIACOES.forEach(function (a) {
        var li = document.createElement('li'); li.className = 'review';
        var p = document.createElement('p'); p.textContent = a.texto;
        var ft = document.createElement('footer'); var b = document.createElement('b'); b.textContent = a.nome;
        ft.appendChild(b); ft.appendChild(document.createTextNode(a.negocio || ''));
        li.appendChild(p); li.appendChild(ft); list.appendChild(li);
      });
      list.hidden = false;
      document.getElementById('reviews-empty').hidden = true;
    }

    /* Figuras Hairline (MIT, @lucasmarkes/hairline): carregadas só quando aparecem na tela */
    var hlMod = null, figs = [];
    function mount(el) {
      if (el.dataset.mounted || el.offsetParent === null) return;
      el.dataset.mounted = '1';
      var load = hlMod || (hlMod = import(new URL('vendor/hairline.min.js', SELF).href));
      load.then(function (m) {
        var fn = m[el.dataset.hairline];
        if (!fn) return;
        var read = el.parentNode.querySelector('[data-hl-read]');
        fn(el, { theme: 'dark', play: !reduce, intensity: 0.6, label: el.getAttribute('aria-label') || undefined, onRead: read ? function (t) { read.textContent = String(t).replace(/^leaf/, 'etapa').replace(/^hub/, 'início').replace(/^rest$/, 'aguardando'); } : undefined });
      }).catch(function () {});
    }
    function loadFigures() { figs.forEach(mount); }
    figs = $$('[data-hairline]');
    if (figs.length && 'IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) { es.forEach(function (x) { if (x.isIntersecting) { mount(x.target); } }); }, { rootMargin: '200px' });
      figs.forEach(function (f) { io.observe(f); });
    }
  });
})();
