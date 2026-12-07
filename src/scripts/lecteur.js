// Lecteur de secours : lit la transcription à voix haute avec les voix du navigateur
// (API Web Speech). Sans audio publié, c'est le « podcast » de la semaine.
(function () {
  var zone = document.querySelector('[data-lecteur]');
  if (!zone || !('speechSynthesis' in window)) { return; }
  zone.hidden = false;

  var lignes = Array.prototype.slice.call(document.querySelectorAll('.script .line'));
  var bouton = zone.querySelector('[data-action="lire"]');
  var stop = zone.querySelector('[data-action="stop"]');
  var statut = zone.querySelector('[data-statut]');
  var index = 0;
  var enCours = false;

  function voixFrancaises() {
    return window.speechSynthesis.getVoices().filter(function (v) { return /^fr/i.test(v.lang); });
  }

  function marquer(i) {
    lignes.forEach(function (l, n) {
      if (n === i) { l.setAttribute('aria-current', 'true'); l.scrollIntoView({ block: 'center', behavior: 'smooth' }); }
      else { l.removeAttribute('aria-current'); }
    });
  }

  function dire(i) {
    if (!enCours || i >= lignes.length) { arreter(); return; }
    index = i;
    marquer(i);
    var hote = lignes[i].dataset.speaker === 'host';
    var voix = voixFrancaises();
    var u = new SpeechSynthesisUtterance(lignes[i].querySelector('.say').textContent);
    u.lang = 'fr-FR';
    if (voix.length) { u.voice = hote ? voix[0] : (voix[1] || voix[0]); }
    u.pitch = hote ? 1 : 0.7;   // si une seule voix existe, on les distingue par la hauteur
    u.onend = function () { dire(i + 1); };
    window.speechSynthesis.speak(u);
    statut.textContent = 'Réplique ' + (i + 1) + ' sur ' + lignes.length;
  }

  function lire() {
    window.speechSynthesis.cancel();
    enCours = !enCours;
    bouton.setAttribute('aria-pressed', String(enCours));
    bouton.textContent = enCours ? '❚❚ Pause' : '▶ Reprendre';
    if (enCours) { dire(index); } else { statut.textContent = 'En pause'; }
  }

  function arreter() {
    enCours = false;
    window.speechSynthesis.cancel();
    index = 0;
    marquer(-1);
    bouton.setAttribute('aria-pressed', 'false');
    bouton.textContent = '▶ Lire la conversation';
    statut.textContent = '';
  }

  bouton.addEventListener('click', lire);
  stop.addEventListener('click', arreter);
  lignes.forEach(function (l, n) {   // cliquer une réplique la lit
    l.addEventListener('click', function () { window.speechSynthesis.cancel(); enCours = true; bouton.setAttribute('aria-pressed', 'true'); bouton.textContent = '❚❚ Pause'; dire(n); });
  });
  window.addEventListener('pagehide', function () { window.speechSynthesis.cancel(); });
})();
