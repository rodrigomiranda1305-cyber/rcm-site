/* RCM Distribuidora: WhatsApp, formulário e medição. Configuração em fontes/config.json. */
(function () {
  var C = window.RCM_SITE, d = document, $ = function (s) { return d.querySelector(s); };
  function mede(evento, origem) {
    (window.dataLayer = window.dataLayer || []).push({ event: evento, origem: origem, pagina: location.pathname });
    if (window.fbq) evento === 'lead_formulario' ? fbq('track', 'Lead', { origem: origem }) : evento === 'clique_whatsapp' ? fbq('track', 'Contact', { origem: origem }) : fbq('trackCustom', evento, { origem: origem });
    if (window.gtag) gtag('event', evento, { origem: origem });
  }
  function zap(texto) { return 'https://wa.me/' + C.whatsapp + '?text=' + encodeURIComponent(texto); }
  d.addEventListener('click', function (e) {
    var a = e.target.closest('a[data-zap]'); if (a) mede('clique_whatsapp', a.dataset.zap);
  });

  // escolha do elevador
  var caixa = $('[data-escolha]');
  if (caixa) caixa.addEventListener('change', function (e) {
    var o = C.escolhas[e.target.value], r = $('.resposta'); if (!o) return;
    r.querySelector('h3').textContent = o.titulo; r.querySelector('p').textContent = o.texto;
    var im = r.querySelector('img'); im.src = C.raiz + 'img/' + o.img; im.alt = o.titulo;
    r.querySelector('a').href = zap(o.msg);
  });

  var quieto = matchMedia('(prefers-reduced-motion:reduce)').matches;

  // máquinas: cada chave liga e desliga; fora da tela a animação para
  d.querySelectorAll('[data-maq]').forEach(function (p) {
    var b = p.querySelector('.chave'), t = b.querySelector('span'), mexeu = false;
    b.setAttribute('role', 'switch');
    function liga(sim) { p.classList.toggle('on', sim); b.setAttribute('aria-checked', sim); t.textContent = sim ? b.dataset.desliga : b.dataset.liga; }
    var nome = p.querySelector('img[alt]:not([alt=""])'); if (nome) b.setAttribute('aria-label', 'Ligar: ' + nome.alt);
    liga(false);
    b.onclick = function () { mexeu = true; liga(!p.classList.contains('on')); mede('ligou_maquina', p.dataset.maq); };
    new IntersectionObserver(function (l) {
      var v = l[0].intersectionRatio; p.classList.toggle('fora', v === 0);
      if (v >= .55 && !mexeu && !quieto && p.dataset.maq !== 'elevador') { mexeu = true; liga(true); }
    }, { threshold: [0, .55] }).observe(p);
  });

  // vídeo: toca mudo quando aparece; "Ouvir com som" recomeça com áudio
  var v = $('.filme video');
  if (v) {
    var som = $('.filme .som'), pausa = $('.filme .pausa'), parado = quieto || (navigator.connection && navigator.connection.saveData);
    var rotulo = function () { pausa.textContent = v.paused ? 'Tocar' : 'Pausar'; pausa.setAttribute('aria-label', v.paused ? 'Tocar vídeo' : 'Pausar vídeo'); som.textContent = v.muted ? 'Ouvir com som' : 'Tirar o som'; };
    ['play', 'pause', 'volumechange'].forEach(function (n) { v.addEventListener(n, rotulo); }); rotulo();
    pausa.onclick = function () { parado = !v.paused; v.paused ? v.play() : v.pause(); };
    som.onclick = function () { if (v.muted) { v.muted = false; v.currentTime = 0; parado = false; v.play(); mede('video_com_som', 'video'); } else v.muted = true; };
    new IntersectionObserver(function (l) {
      if (l[0].isIntersecting && !parado) v.play().catch(function () {}); else if (!l[0].isIntersecting) v.pause();
    }, { threshold: .3 }).observe(v);
  }

  // barra do celular: some quando já há botão na tela
  var barra = $('.barra'), vistos = new Set();
  var io = new IntersectionObserver(function (l) {
    l.forEach(function (x) { x.isIntersecting ? vistos.add(x.target) : vistos.delete(x.target); });
    var some = vistos.size > 0; barra.classList.toggle('some', some); barra.inert = some;
  });
  d.querySelectorAll('[data-acoes],form').forEach(function (x) { io.observe(x); });

  // formulário
  var f = $('form'), tel = f.whatsapp;
  tel.addEventListener('input', function () {
    var n = tel.value.replace(/\D/g, ''); if (n.length > 11 && n.slice(0, 2) === '55') n = n.slice(2); n = n.slice(0, 11);
    tel.value = n.length > 6 ? '(' + n.slice(0, 2) + ') ' + n.slice(2, n.length - 4) + '-' + n.slice(-4) : n.length > 2 ? '(' + n.slice(0, 2) + ') ' + n.slice(2) : n;
  });
  function erro(campo, msg) {
    var c = f[campo]; c.setAttribute('aria-invalid', msg ? 'true' : 'false'); d.getElementById('erro-' + campo).textContent = msg; return !msg;
  }
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    var nome = f.nome.value.trim(), n = tel.value.replace(/\D/g, '');
    var a = erro('nome', nome.length < 2 ? 'Escreva o seu nome.' : ''), b = erro('whatsapp', n.length < 10 ? 'Escreva o número com DDD, por exemplo (62) 99999-9999.' : '');
    if (!a) return f.nome.focus(); if (!b) return tel.focus();
    var dados = { nome: nome, whatsapp: '55' + n, cidade: f.cidade.value.trim(), interesse: f.interesse.value, pagina: location.pathname, origem: location.search.slice(0, 300) };
    var link = zap('Olá! Deixei meus dados no site.\nNome: ' + nome + '\nWhatsApp: ' + tel.value + (dados.cidade ? '\nCidade: ' + dados.cidade : '') + '\nPreciso de: ' + dados.interesse);
    var aviso = $('.aviso');
    function mostra(t, comLink) {
      aviso.textContent = t; aviso.hidden = false;
      if (comLink) { var x = d.createElement('a'); x.href = link; x.target = '_blank'; x.rel = 'noopener'; x.textContent = ' Abrir o WhatsApp'; x.style.color = 'inherit'; aviso.append(x); }
    }
    if (!C.leads_url) {           // sem banco ligado: os dados seguem prontos pelo WhatsApp
      mede('lead_formulario', 'whatsapp'); window.open(link, '_blank', 'noopener');
      return mostra('Seus dados estão prontos no WhatsApp. Toque em enviar por lá para a RCM receber.', true);
    }
    var bt = f.querySelector('button'); bt.disabled = true;
    fetch(C.leads_url, { method: 'POST', headers: { 'Content-Type': 'application/json', apikey: C.leads_chave, Prefer: 'return=minimal' }, body: JSON.stringify(dados) })
      .then(function (r) { if (!r.ok) throw r.status; mede('lead_formulario', 'banco'); f.reset(); mostra('Recebemos seus dados. A RCM chama você no WhatsApp.'); })
      .catch(function () { mostra('Não conseguimos gravar agora. Mande os mesmos dados pelo WhatsApp:', true); })
      .finally(function () { bt.disabled = false; });
  });
})();
