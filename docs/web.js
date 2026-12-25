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
  // Estils publicats després de construir la web: surten del catàleg. És text d'altra gent, i només s'hi posa com a text.
  document.querySelectorAll('[data-estils]').forEach(async llista => {
    const base = llista.dataset.estils, posa = (pare, nom, props) => pare.appendChild(Object.assign(document.createElement(nom), props));
    const {styles} = await fetch(base + 'catalog.json').then(r => r.ok ? r.json() : {styles: []}).catch(() => ({styles: []}));
    const hi = new Set([...llista.children].map(x => x.dataset.id)), ll = llista.closest('[lang]').lang;
    for (const e of styles) {
      if (hi.has(e.id) || e.category !== llista.dataset.grup) continue;
      const li = posa(llista, 'li', {});
      li.dataset.id = e.id;
      posa(li, 'img', {src: base + encodeURI(e.image), alt: '', loading: 'lazy'});
      posa(li, 'h3', {textContent: (e.names || {})[ll] || e.name});
      posa(li, 'p', {textContent: (e.descriptions || {})[ll] || e.description});
      const autor = posa(li, 'p', {className: 'autor', textContent: llista.dataset.de + ' '});
      if (/^https:\/\//.test(e.author_url)) posa(autor, 'a', {href: e.author_url, textContent: e.author});
      else autor.append(e.author);
      posa(li, 'a', {className: 'boto', href: base + encodeURI(e.file), textContent: llista.dataset.baixa});
    }
  });
  // Sense moviment si el sistema ho demana.
  if (matchMedia('(prefers-reduced-motion: reduce)').matches)
    document.querySelectorAll('video[autoplay]').forEach(v => { v.removeAttribute('autoplay'); v.pause(); });
}
