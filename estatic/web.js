{
  // Canvia la llum del render de la portada.
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-llum]');
    if (b) {
      const hero = b.closest('.hero');
      hero.querySelectorAll('[data-llum]').forEach(x => x.setAttribute('aria-pressed', x === b));
      hero.querySelector('.escena').classList.toggle('sola', b.dataset.llum === 'interior'); // un altre punt de vista
      hero.querySelectorAll('.escena img[data-nom]').forEach(i => i.classList.toggle('on', i.dataset.nom === b.dataset.llum));
    }
    const c = e.target.closest('[data-copia]');
    if (c) navigator.clipboard.writeText(c.dataset.copia).then(() => {
      const abans = c.textContent;
      c.textContent = c.dataset.fet;
      setTimeout(() => { c.textContent = abans; }, 1800);
    }).catch(() => {});
  });
  // Arrossega la línia entre l'esbós i el render.
  document.addEventListener('input', e => {
    if (e.target.matches('.escena input')) e.target.parentNode.style.setProperty('--tall', e.target.value + '%');
  });
  // Sense moviment si el sistema ho demana.
  if (matchMedia('(prefers-reduced-motion: reduce)').matches)
    document.querySelectorAll('video[autoplay]').forEach(v => { v.removeAttribute('autoplay'); v.pause(); });
}
