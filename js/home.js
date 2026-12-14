/* MPMC ARTS v6: abas, formulário que abre o WhatsApp, ampliação de imagens, medição de cliques. Sem dependências. */
document.documentElement.classList.add('js');
(function () {
  'use strict';
  var WA = '5535998685089';

  /* Medição: cada clique em [data-track] vira um evento em window.dataLayer (e no gtag, se um dia for instalado). */
  window.dataLayer = window.dataLayer || [];
  function track(name, data) {
    var ev = Object.assign({ event: name, pagina: location.pathname }, data || {});
    window.dataLayer.push(ev);
    if (typeof window.gtag === 'function') window.gtag('event', name, data || {});
  }
  var params = new URLSearchParams(location.search);
  var origem = params.get('utm_source') || params.get('origem') || '';

  document.addEventListener('DOMContentLoaded', function () {
    document.addEventListener('click', function (e) {
      var a = e.target.closest('[data-track]');
      if (!a) return;
      track('clique_' + a.dataset.track, { servico: a.dataset.service || '', posicao: a.dataset.place || '' });
    });

    /* Abas acessíveis (setas mudam de aba) */
    document.querySelectorAll('[role="tablist"]').forEach(function (list) {
      var tabs = Array.prototype.slice.call(list.querySelectorAll('[role="tab"]'));
      function select(tab, focus) {
        tabs.forEach(function (t) {
          var on = t === tab;
          t.setAttribute('aria-selected', on);
          t.tabIndex = on ? 0 : -1;
          document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
        });
        if (focus) tab.focus({ preventScroll: true });
      }
      tabs.forEach(function (t, i) {
        t.addEventListener('click', function () { select(t); track('aba', { aba: t.textContent.trim() }); });
        t.addEventListener('keydown', function (e) {
          var d = (e.key === 'ArrowDown' || e.key === 'ArrowRight') ? 1 : (e.key === 'ArrowUp' || e.key === 'ArrowLeft') ? -1 : 0;
          if (!d) return;
          e.preventDefault();
          select(tabs[(i + d + tabs.length) % tabs.length], true);
        });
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
        var linhas = [
          'Olá! Quero um orçamento.',
          'Nome: ' + f.nome.value.trim(),
          'Negócio: ' + f.negocio.value.trim(),
          'WhatsApp: ' + f.whatsapp.value.trim(),
          'Serviço: ' + f.servico.value
        ];
        var msg = f.mensagem.value.trim();
        if (msg) linhas.push('Sobre: ' + msg);
        linhas.push('(enviado pelo site' + (origem ? ', origem ' + origem.slice(0, 30) : '') + ')');
        track('formulario_envio', { servico: f.servico.value, origem: origem });
        window.open('https://wa.me/' + WA + '?text=' + encodeURIComponent(linhas.join('\n')), '_blank', 'noopener');
      });
      form.addEventListener('input', function (e) {
        if (e.target.getAttribute('aria-invalid') === 'true') e.target.setAttribute('aria-invalid', 'false');
      });
    }

    /* Ampliar imagens do portfólio */
    var box = document.getElementById('lightbox');
    if (box && typeof box.showModal === 'function') {
      var img = box.querySelector('img');
      document.querySelectorAll('[data-lightbox]').forEach(function (a) {
        a.addEventListener('click', function (e) {
          e.preventDefault();
          var src = a.querySelector('img');
          img.src = a.getAttribute('href');
          img.alt = src ? src.alt : '';
          box.showModal();
          track('portfolio_ampliar', { peca: img.alt });
        });
      });
      box.querySelector('.lightbox__close').addEventListener('click', function () { box.close(); });
      box.addEventListener('click', function (e) { if (e.target === box) box.close(); });
    }

    /* Avaliações reais: adicione objetos {texto, nome, negocio} aqui quando houver autorização do cliente. */
    var AVALIACOES = [];
    var list = document.getElementById('reviews-list'), empty = document.getElementById('reviews-empty');
    if (list && AVALIACOES.length) {
      AVALIACOES.forEach(function (r) {
        var fig = document.createElement('figure'); fig.className = 'review';
        var q = document.createElement('blockquote'); q.textContent = r.texto;
        var c = document.createElement('figcaption'); c.textContent = r.nome + (r.negocio ? ', ' + r.negocio : '');
        fig.appendChild(q); fig.appendChild(c); list.appendChild(fig);
      });
      if (empty) empty.hidden = true;
    }
  });
})();
