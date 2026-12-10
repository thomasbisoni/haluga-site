/* Medição de cliques (GA4). Cada botão marcado tem data-evento e, se couber,
   data-pagina, data-equipamento e data-categoria. Enquanto o GA4 não estiver
   instalado (window.gtag ausente), os eventos só vão para window.dataLayer. */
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
})();
