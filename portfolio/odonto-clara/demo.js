/* Odonto Clara (demonstração): escolher dia e horário. Nada é enviado. */
(function () {
  var box = document.querySelector('[data-demo-agenda]');
  if (!box) return;
  ['.days', '.times'].forEach(function (sel) {
    var g = box.querySelector(sel);
    g.addEventListener('click', function (e) {
      var b = e.target.closest('button');
      if (!b || b.disabled) return;
      g.querySelectorAll('button').forEach(function (x) { if (!x.disabled) x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
    });
  });
  box.querySelector('[data-confirm]').addEventListener('click', function () {
    var d = box.querySelector('.days [aria-pressed="true"]');
    var t = box.querySelector('.times [aria-pressed="true"]');
    box.querySelector('output').textContent = 'Demonstração: horário ' + d.lastChild.textContent + ' de dezembro, ' + t.textContent + ' selecionado. Num site real, este botão abre a conversa com a recepção.';
  });
})();
