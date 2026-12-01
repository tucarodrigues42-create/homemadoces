// Google Analytics 4: conta as visitas e cada clique nos botões de pedido.
// O ID vem do atributo data-ga desta tag (definido em build/build.py, GA4_ID).
// Cada clique em um elemento com data-track vira o evento "clique_pedido" com:
//   canal  = instadelivery | ifood | whatsapp | inicio
//   local  = onde estava o botão (hero, header, cardapio, final, barra, produto, encomenda, 404)
//   produto = nome do produto, nos cards de produto e de encomenda
(function () {
  var tag = document.currentScript;
  var id = tag && tag.getAttribute('data-ga');
  if (!id) return;
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  window.gtag = gtag;
  gtag('js', new Date());
  gtag('config', id);

  var CANAIS = { pedido: 'instadelivery', ifood: 'ifood', whatsapp: 'whatsapp', inicio: 'inicio' };
  document.addEventListener('click', function (ev) {
    var el = ev.target.closest && ev.target.closest('[data-track]');
    if (!el) return;
    var partes = el.getAttribute('data-track').split('-');
    var params = {
      canal: CANAIS[partes[0]] || partes[0],
      local: partes.slice(1).join('-') || 'site',
      link_url: el.href || ''
    };
    var card = el.closest('.product, .order-card');
    var titulo = card && card.querySelector('h3');
    if (titulo) params.produto = titulo.textContent.trim();
    gtag('event', 'clique_pedido', params);
  });
})();
