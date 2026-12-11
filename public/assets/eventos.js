/* Medição de cliques (GA4 G-8E69CESTZ3, pela tag do Google GTM-MQXBBDRB no <head>).
   Cada botão marcado tem data-evento e, se couber, data-pagina, data-equipamento
   e data-categoria. Os eventos vão por gtag('event', ...) para a tag do Google. */
(function () {
  window.dataLayer = window.dataLayer || [];
  document.addEventListener('click', function (e) {
    var el = e.target.closest ? e.target.closest('[data-evento]') : null;
    if (!el) return;
    var p = {
      pagina: el.dataset.pagina || location.pathname,
      equipamento: el.dataset.equipamento || '',
      categoria: el.dataset.categoria || ''
    };
    try {
      if (typeof window.gtag === 'function') window.gtag('event', el.dataset.evento, p);
      else window.dataLayer.push(Object.assign({ event: el.dataset.evento }, p));
    } catch (err) {}
  }, true);
  document.addEventListener('click', function (e) {
    document.querySelectorAll('details.dd[open]').forEach(function (d) { if (!d.contains(e.target)) d.removeAttribute('open'); });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') document.querySelectorAll('details.dd[open]').forEach(function (d) { d.removeAttribute('open'); });
  });
})();
