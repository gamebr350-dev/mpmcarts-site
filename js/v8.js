/* MPMC ARTS v8: menu novo, objetos 3D em CSS (mouse e toque), antes e depois, chat de demonstração,
   notebook com layouts, smartphone 3D, anúncio animado e formulário de contato com prévia da mensagem.
   Sem dependências externas. Com "reduzir movimento" ou aparelho fraco, tudo fica parado e funcional. */
(function () {
  'use strict';
  var WA = '5535998685089';
  var mqReduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  var weak = (navigator.hardwareConcurrency && navigator.hardwareConcurrency <= 2) || (navigator.deviceMemory && navigator.deviceMemory <= 2);
  var no3d = mqReduce.matches || weak;
  if (no3d) document.documentElement.classList.add('no3d');
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function press(group, btn) { group.forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); }); }
  function track(name, data) { window.dataLayer = window.dataLayer || []; window.dataLayer.push(Object.assign({ event: name, pagina: location.pathname }, data || {})); }

  document.addEventListener('DOMContentLoaded', function () {
    /* ---------- Menu ---------- */
    var nav = $('[data-nav8]');
    if (nav) {
      var more = $('[data-more]', nav), drop = $('#mais-menu');
      function closeMore() { if (more) { more.setAttribute('aria-expanded', 'false'); drop.hidden = true; } }
      if (more) {
        more.addEventListener('click', function () { var o = more.getAttribute('aria-expanded') !== 'true'; more.setAttribute('aria-expanded', o ? 'true' : 'false'); drop.hidden = !o; });
        document.addEventListener('click', function (e) { if (!e.target.closest('.nav8__more')) closeMore(); });
        drop.addEventListener('focusout', function (e) { if (!e.relatedTarget || !e.relatedTarget.closest('.nav8__more')) closeMore(); });
      }
      var burger = $('[data-mmenu]', nav), mm = $('#mmenu');
      function setMenu(o) {
        burger.setAttribute('aria-expanded', o ? 'true' : 'false'); mm.hidden = !o; nav.classList.toggle('is-open', o);
        $('.sr', burger).textContent = o ? 'Fechar menu' : 'Abrir menu';
        document.body.style.overflow = o ? 'hidden' : '';
      }
      if (burger) {
        burger.addEventListener('click', function () { setMenu(burger.getAttribute('aria-expanded') !== 'true'); });
        $$('a', mm).forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
      }
      document.addEventListener('keydown', function (e) {
        if (e.key !== 'Escape') return;
        if (more && more.getAttribute('aria-expanded') === 'true') { closeMore(); more.focus(); }
        if (burger && burger.getAttribute('aria-expanded') === 'true') { setMenu(false); burger.focus(); }
      });
      window.matchMedia('(min-width: 1101px)').addEventListener('change', function (m) { if (m.matches && burger) setMenu(false); });
    }

    /* ---------- Inclinação 3D: mouse inclina; no toque, arrastar na horizontal gira (a rolagem vertical continua livre) ---------- */
    function tilt(el, max, onTap) {
      if (no3d) { if (onTap) el.addEventListener('click', onTap); return; }
      max = max || 10;
      var raf = 0, tx = 0, ty = 0, gx = 50, gy = 30;
      function paint() { raf = 0; el.style.setProperty('--rx', tx.toFixed(2) + 'deg'); el.style.setProperty('--ry', ty.toFixed(2) + 'deg'); el.style.setProperty('--gx', gx + '%'); el.style.setProperty('--gy', gy + '%'); }
      function req() { if (!raf) raf = requestAnimationFrame(paint); }
      el.addEventListener('pointermove', function (e) {
        if (e.pointerType !== 'mouse') return;
        var r = el.getBoundingClientRect(), px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height;
        el.classList.add('is-live'); ty = (px - 0.5) * 2 * max; tx = -(py - 0.5) * 2 * max * 0.7; gx = Math.round(px * 100); gy = Math.round(py * 100); req();
      });
      el.addEventListener('pointerleave', function (e) { if (e.pointerType !== 'mouse') return; el.classList.remove('is-live'); tx = ty = 0; req(); });
      var sx = 0, sy = 0, base = 0, dragging = false, moved = false, id = null;
      el.addEventListener('pointerdown', function (e) { if (e.pointerType === 'mouse') return; sx = e.clientX; sy = e.clientY; base = ty; dragging = false; moved = false; id = e.pointerId; });
      el.addEventListener('pointermove', function (e) {
        if (e.pointerType === 'mouse' || e.pointerId !== id) return;
        var dx = e.clientX - sx, dy = e.clientY - sy;
        if (!dragging && Math.abs(dx) > 8 && Math.abs(dx) > Math.abs(dy)) { dragging = true; el.classList.add('is-live', 'is-dragging'); }
        if (dragging) { moved = true; ty = Math.max(-max * 2.5, Math.min(max * 2.5, base + dx * 0.25)); tx = 0; req(); }
      });
      function end() { if (id === null) return; id = null; if (dragging) { el.classList.remove('is-live', 'is-dragging'); dragging = false; setTimeout(function () { ty = 0; req(); }, 900); } }
      el.addEventListener('pointerup', end); el.addEventListener('pointercancel', end);
      el.addEventListener('click', function (e) { if (moved) { moved = false; e.preventDefault(); e.stopPropagation(); return; } if (onTap) onTap(e); }, true);
    }
    $$('[data-tilt]').forEach(function (el) {
      if (el.matches('[data-stack]')) return;
      tilt(el, el.classList.contains('bot') ? 4 : 9);
    });

    /* ---------- Pilha de artes ---------- */
    $$('[data-stack]').forEach(function (st) {
      tilt(st, 12);
      st.addEventListener('click', function () {
        var o = st.getAttribute('aria-pressed') !== 'true';
        st.setAttribute('aria-pressed', o ? 'true' : 'false');
        track('pilha_artes', { aberta: o });
      });
    });

    /* ---------- Antes e depois ---------- */
    $$('[data-cmp]').forEach(function (c) {
      var r = $('[data-cmp-range]', c);
      function set() { c.style.setProperty('--p', r.value + '%'); }
      r.addEventListener('input', set); set();
    });
    $$('[data-cmpwrap]').forEach(function (w) {
      var btns = $$('[data-cmp-pick]', w), c = $('[data-cmp]', w);
      btns.forEach(function (b) {
        b.addEventListener('click', function () {
          press(btns, b);
          var a = $('[data-cmp-after]', w), be = $('[data-cmp-before]', w);
          a.src = b.dataset.after; a.alt = 'Depois: arte profissional da marca fictícia ' + b.dataset.name;
          be.src = b.dataset.before;
          $('[data-cmp-name]', w).textContent = b.dataset.name + ':'; $('[data-cmp-why]', w).textContent = b.dataset.why;
          var rg = $('[data-cmp-range]', c); rg.value = 50; c.style.setProperty('--p', '50%');
          track('antes_depois', { segmento: b.dataset.cmpPick });
        });
      });
    });

    /* ---------- Notebook com layouts ---------- */
    $$('[data-laptopwrap]').forEach(function (w) {
      var btns = $$('[data-lay]', w), img = $('[data-lay-img]', w), lap = $('.laptop', w);
      function go(b) {
        if (!b || b.getAttribute('aria-pressed') === 'true') return;
        press(btns, b);
        var swap = function () { img.src = b.dataset.src; img.alt = b.dataset.alt; img.classList.remove('is-out'); };
        if (no3d) { swap(); return; }
        img.classList.add('is-out'); setTimeout(swap, 220);
        track('notebook_layout', { layout: b.dataset.lay });
      }
      btns.forEach(function (b) { b.addEventListener('click', function () { go(b); }); });
      var sx = 0, sy = 0, sid = null;
      lap.addEventListener('pointerdown', function (e) { if (e.pointerType === 'mouse') return; sx = e.clientX; sy = e.clientY; sid = e.pointerId; });
      lap.addEventListener('pointerup', function (e) {
        if (e.pointerId !== sid) return; sid = null;
        var dx = e.clientX - sx, dy = e.clientY - sy;
        if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) {
          var i = btns.findIndex(function (b) { return b.getAttribute('aria-pressed') === 'true'; });
          go(btns[(i + (dx < 0 ? 1 : -1) + btns.length) % btns.length]);
        }
      });
    });

    /* ---------- Smartphone 3D ---------- */
    $$('[data-p3dwrap]').forEach(function (w) {
      var p = $('[data-p3d]', w), ph = $('.phone', w), go = $$('[data-p3d-go]', w);
      var ry = -18, rx = -4;
      function apply() { p.style.setProperty('--ry', ry + 'deg'); p.style.setProperty('--rx', rx + 'deg'); }
      function screen(n) { if (!ph) return; ph.dataset.current = n; press(go, $('[data-p3d-go="' + n + '"]', w)); if (Math.abs(((ry % 360) + 540) % 360 - 180) < 90) { ry = 0; apply(); } }
      go.forEach(function (b) { b.addEventListener('click', function () { screen(b.dataset.p3dGo); track('smartphone_tela', { tela: b.dataset.p3dGo }); }); });
      $$('[data-p3d-turn]', w).forEach(function (b) { b.addEventListener('click', function () { ry += 45 * +b.dataset.p3dTurn; apply(); }); });
      if (ph) ph.addEventListener('click', function (e) { var g = e.target.closest('[data-go]'); if (g) press(go, $('[data-p3d-go="' + g.dataset.go + '"]', w)); });
      if (no3d) { ry = 0; rx = 0; apply(); return; }
      apply();
      var sx = 0, sy = 0, bx = 0, by = 0, drag = false, moved = false, id = null;
      p.addEventListener('pointerdown', function (e) { sx = e.clientX; sy = e.clientY; bx = ry; by = rx; drag = false; moved = false; id = e.pointerId; });
      p.addEventListener('pointermove', function (e) {
        if (e.pointerId !== id) return;
        var dx = e.clientX - sx, dy = e.clientY - sy;
        if (!drag) {
          var horiz = Math.abs(dx) > 6 && Math.abs(dx) > Math.abs(dy);
          if (horiz || (e.pointerType === 'mouse' && Math.abs(dy) > 6)) { drag = true; p.classList.add('is-dragging'); try { p.setPointerCapture(id); } catch (x) {} }
        }
        if (drag) { moved = true; ry = bx + dx * 0.6; if (e.pointerType === 'mouse') rx = Math.max(-25, Math.min(25, by - dy * 0.3)); apply(); }
      });
      function end(e) { if (e.pointerId !== id) return; id = null; if (drag) { drag = false; p.classList.remove('is-dragging'); track('smartphone_girar', {}); } }
      p.addEventListener('pointerup', end); p.addEventListener('pointercancel', end);
      p.addEventListener('click', function (e) { if (moved) { moved = false; e.preventDefault(); e.stopPropagation(); } }, true);
    });


    /* ---------- WhatsApp no smartphone 3D: mensagens chegam uma a uma ---------- */
    $$('[data-wa]').forEach(function (wa) {
      if (window.matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) return;
      var msgs = $$('.wa__m:not(.wa__typing)', wa), typing = $('.wa__typing', wa), log = $('.wa__log', wa), i = 0, t = 0;
      wa.classList.add('is-anim');
      function step() {
        if (i >= msgs.length) { t = setTimeout(function () { msgs.forEach(function (m) { m.classList.toggle('is-on', false); }); i = 0; step(); }, 6000); return; }
        var m = msgs[i], bot = m.classList.contains('wa__m--in');
        if (bot) { typing.classList.add('is-on'); log.appendChild(typing); }
        t = setTimeout(function () { typing.classList.toggle('is-on', false); m.classList.add('is-on'); i++; t = setTimeout(step, 900); }, bot ? 1300 : 500);
      }
      new IntersectionObserver(function (en) { en.forEach(function (x) { if (x.isIntersecting) { if (!t) step(); } else { clearTimeout(t); t = 0; } }); }, { threshold: 0.35 }).observe(wa);
    });

    /* ---------- Chat de demonstração (respostas prontas, nada sai do site) ---------- */
    $$('[data-bot]').forEach(function (bot) {
      var log = $('[data-bot-log]', bot), form = $('[data-bot-form]', bot), input = $('input', form), chips = $('[data-bot-chips]', bot);
      var state = { step: null, svc: null };
      var R = {
        horario: 'Abrimos de terça a sábado, das 9h às 20h. Quer que eu veja um horário para você?',
        precos: 'Corte R$ 45, barba R$ 35 e corte + barba R$ 70. Quer agendar algum?',
        local: 'Ficamos na Rua Exemplo, 77, no Centro. Tem estacionamento na rua. Posso agendar seu horário?',
        humano: 'Claro! Vou avisar o barbeiro responsável e ele responde por aqui assim que terminar o atendimento.',
        agendar: 'Ótimo! Qual serviço você quer?',
        nao: 'Posso ajudar com horários, preços, endereço e agendamento. Para outro assunto, chamo uma pessoa da equipe.'
      };
      function add(txt, who, cls) { var p = document.createElement('p'); p.className = 'msg msg--' + who + (cls ? ' ' + cls : ''); p.textContent = txt; log.appendChild(p); log.scrollTop = log.scrollHeight; return p; }
      function setChips(list) {
        chips.textContent = '';
        list.forEach(function (c) { var b = document.createElement('button'); b.type = 'button'; b.textContent = c[1]; b.dataset.botAsk = c[0]; chips.appendChild(b); });
      }
      var DEF = [['horario', 'Que horas vocês abrem?'], ['precos', 'Quanto custa o corte?'], ['agendar', 'Quero agendar'], ['local', 'Onde fica?']];
      function reply(key) {
        var t = add('digitando…', 'in', 'msg--typing');
        setTimeout(function () {
          t.remove();
          if (key === 'agendar') { add(R.agendar, 'in'); state.step = 'svc'; setChips([['s:Corte', 'Corte'], ['s:Barba', 'Barba'], ['s:Corte e barba', 'Corte e barba']]); return; }
          if (key.indexOf('s:') === 0) { state.svc = key.slice(2); add('Para amanhã tenho 10h, 14h30 e 17h. Qual fica melhor?', 'in'); state.step = 'hora'; setChips([['h:10h', '10h'], ['h:14h30', '14h30'], ['h:17h', '17h']]); return; }
          if (key.indexOf('h:') === 0) { add('Pronto! ' + state.svc + ' amanhã às ' + key.slice(2) + '. Te mando um lembrete uma hora antes. Posso ajudar em algo mais?', 'in'); state.step = null; setChips(DEF); track('demo_ia_agendou', {}); return; }
          add(R[key] || R.nao, 'in'); setChips(DEF);
        }, mqReduce.matches ? 0 : 650);
      }
      function intent(txt) {
        var t = txt.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
        if (state.step === 'svc') { if (/barba/.test(t) && /corte|cabelo/.test(t)) return 's:Corte e barba'; if (/barba/.test(t)) return 's:Barba'; if (/corte|cabelo/.test(t)) return 's:Corte'; }
        if (state.step === 'hora') { var m = t.match(/\b(10|14|17)/); if (m) return 'h:' + ({ 10: '10h', 14: '14h30', 17: '17h' })[m[1]]; }
        if (/agend|marcar|horario livre|reserv|vaga/.test(t)) return 'agendar';
        if (/hora|abre|abrem|funciona|aberto|fecha/.test(t)) return 'horario';
        if (/preco|valor|quanto|custa|corte|barba/.test(t)) return 'precos';
        if (/onde|endereco|local|fica|rua/.test(t)) return 'local';
        if (/pessoa|humano|atendente|falar com/.test(t)) return 'humano';
        return 'nao';
      }
      chips.addEventListener('click', function (e) {
        var b = e.target.closest('[data-bot-ask]'); if (!b) return;
        add(b.textContent, 'out'); reply(b.dataset.botAsk); track('demo_ia', { pergunta: b.dataset.botAsk });
      });
      form.addEventListener('submit', function (e) {
        e.preventDefault(); var v = input.value.trim(); if (!v) return;
        add(v.slice(0, 120), 'out'); input.value = ''; reply(intent(v)); track('demo_ia', { pergunta: 'texto' });
      });
    });

    /* ---------- Anúncio animado: roda só quando aparece, com botão de pausa ---------- */
    $$('[data-mad]').forEach(function (m) {
      var btn = m.parentNode.querySelector('[data-mad-toggle]');
      if (mqReduce.matches) { if (btn) btn.hidden = true; return; }
      var paused = false;
      if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { es.forEach(function (x) { m.classList.toggle('is-playing', x.isIntersecting); }); }, { threshold: 0.3 }).observe(m);
      else m.classList.add('is-playing');
      if (btn) btn.addEventListener('click', function () { paused = !paused; m.classList.toggle('is-paused', paused); btn.setAttribute('aria-pressed', paused ? 'true' : 'false'); btn.textContent = paused ? 'Continuar animação' : 'Pausar animação'; });
    });

    /* ---------- Vídeos de Mais Serviços: tocam sem som só quando aparecem ---------- */
    if (!mqReduce.matches && 'IntersectionObserver' in window) {
      var vio = new IntersectionObserver(function (es) { es.forEach(function (x) { var v = x.target; if (x.isIntersecting) { v.preload = 'auto'; var pr = v.play(); if (pr && pr.catch) pr.catch(function () {}); } else v.pause(); }); }, { threshold: 0.4 });
      $$('.xsvc video').forEach(function (v) { vio.observe(v); });
    }

    /* ---------- Vídeos em ciclo: rodam sem som quando aparecem, com botão de pausa ---------- */
    $$('[data-loop]').forEach(function (v) {
      var wrap = v.closest('[data-loopwrap]'), btn = $('[data-loop-toggle]', wrap), stopped = mqReduce.matches;
      function play() { v.muted = true; var pr = v.play(); if (pr && pr.catch) pr.catch(function () {}); }
      function paint() { wrap.classList.toggle('is-playing', !v.paused); btn.setAttribute('aria-label', v.paused ? 'Reproduzir o vídeo sem som' : 'Pausar o vídeo'); }
      v.addEventListener('play', paint); v.addEventListener('pause', paint);
      btn.addEventListener('click', function () { stopped = !v.paused; if (stopped) v.pause(); else play(); });
      if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { es.forEach(function (x) { if (!x.isIntersecting) v.pause(); else if (!stopped) play(); }); }, { threshold: 0.3 }).observe(v);
    });

    /* ---------- Exemplos com som: um de cada vez ---------- */
    var solos = $$('[data-solo]');
    solos.forEach(function (v) {
      v.addEventListener('play', function () { solos.forEach(function (o) { if (o !== v) o.pause(); }); track('motion_play', { video: v.getAttribute('aria-label') }); });
    });

    /* ---------- Contato: monta a mensagem, a pessoa revisa e envia ---------- */
    var cf = document.getElementById('contact-form');
    if (cf) {
      var MSG = JSON.parse(cf.dataset.msgs || '{}');
      var f = cf.elements, prev = $('[data-preview]', cf), reset = $('[data-preview-reset]', cf), err = document.getElementById('c-err');
      var edited = false;
      var q = new URLSearchParams(location.search), s = q.get('servico');
      if (s && MSG[s]) f.servico.value = s;
      function compose() {
        var key = f.servico.value, lines = [MSG[key] || 'Olá! Quero um orçamento da MPMC ARTS.'];
        if (f.nome.value.trim()) lines.push('Meu nome é ' + f.nome.value.trim() + (f.empresa.value.trim() ? ', da ' + f.empresa.value.trim() : '') + '.');
        if (f.segmento.value.trim()) lines.push('Meu negócio: ' + f.segmento.value.trim() + '.');
        if (f.detalhes.value.trim()) lines.push(f.detalhes.value.trim());
        return lines.join('\n');
      }
      function refresh() { if (!edited) prev.value = compose(); }
      cf.addEventListener('input', function (e) {
        if (e.target === prev) { edited = true; reset.hidden = false; return; }
        if (e.target.getAttribute('aria-invalid') === 'true') e.target.setAttribute('aria-invalid', 'false');
        refresh();
      });
      cf.addEventListener('change', refresh);
      reset.addEventListener('click', function () { edited = false; reset.hidden = true; prev.value = compose(); prev.focus(); });
      refresh();
      cf.addEventListener('submit', function (e) {
        e.preventDefault();
        var bad = [];
        if (!f.servico.value) bad.push(f.servico);
        if (f.nome.value.trim().length < 2) bad.push(f.nome);
        if (prev.value.trim().length < 5) bad.push(prev);
        $$('[aria-invalid]', cf).forEach(function (x) { x.setAttribute('aria-invalid', 'false'); });
        if (bad.length) { bad.forEach(function (x) { x.setAttribute('aria-invalid', 'true'); }); err.textContent = 'Escolha o serviço e diga seu nome para montarmos a mensagem.'; err.hidden = false; bad[0].focus(); return; }
        err.hidden = true;
        track('contato_whatsapp', { servico: f.servico.value, editada: edited });
        window.open('https://wa.me/' + WA + '?text=' + encodeURIComponent(prev.value.trim()), '_blank', 'noopener');
      });
    }
  });
})();
