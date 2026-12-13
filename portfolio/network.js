(() => {
  'use strict';
  const $ = s => document.querySelector(s);
  const all = s => [...document.querySelectorAll(s)];
  const select = $('#chooser'), reset = $('#reset');
  const works = all('article[data-by]'), persons = all('[data-person]');
  const main = $('#publications'), research = $('#research'), list = $('#works');
  let current = '', moved = false;

  function paint(id) {
    for (const edge of all('[data-pair]')) {
      const matching = edge.dataset.pair.split(' ').includes(id);
      edge.classList.toggle('active', !!id && matching);
      edge.classList.toggle('muted', !!id && !matching);
    }
  }
  function filter(id) {
    const choice = [...select.options].find(o => o.value === id);
    current = choice ? id : '';
    select.value = current;
    let count = 0;
    for (const work of works) {
      work.hidden = !!current && !work.dataset.by.split(' ').includes(current);
      if (!work.hidden) count++;
    }
    for (const year of all('.year')) year.hidden = !year.querySelector('article:not([hidden])');
    for (const node of persons) {
      node.setAttribute('aria-pressed', String(current === node.dataset.person));
    }
    for (const link of all('.by')) {
      if (link.dataset.author === current) link.setAttribute('aria-current','true');
      else link.removeAttribute('aria-current');
    }
    let message = count + (count === 1 ? ' work' : ' works');
    if (current) message += ' with ' + choice.textContent;
    $('#status').textContent = message;
    $('#tip').hidden = !!current;
    $('#showResults').hidden = !current;
    $('#showResults').textContent = 'View ' + message;
    $('#heading').textContent = current ? 'Joint publications' : 'Publications and preprints';
    reset.disabled = !(current || moved);
    paint(current);
  }

  function setAuthor(id, reveal = false) {
    if (id === 'talukdar' || id === current) id = '';
    const hash = id ? '#author-' + id : '#publications';
    try { history.replaceState(null, '', hash); }
    catch { location.hash = hash; }
    filter(id);
    if (reveal) {
      list.scrollIntoView({block:'start'});
      $('#heading').focus({preventScroll:true});
    }
  }
  function navigate() {
    const hash = location.hash.slice(1);
    const anchor = document.getElementById(hash);
    const reading = hash === 'research' || !!(anchor && research.contains(anchor));
    research.hidden = !reading;
    main.hidden = reading;
    const page = reading ? 'research' : hash === 'collaborations' ? 'collaborations' : 'publications';
    const title = reading ? 'Research' : 'Publications and collaborations';
    document.title = title + ' · Sarthak Talukdar';
    for (const a of all('nav a')) {
      if (a.hash === '#' + page) a.setAttribute('aria-current', 'page');
      else a.removeAttribute('aria-current');
    }
    if (!reading) filter(hash.startsWith('author-') ? hash.slice(7) : '');
    $('.skip').href = reading ? '#ai-for-science' : '#works';
    $('.skip').textContent = reading ? 'Skip to research' : 'Skip to the publication list';
    if (hash === 'research' || hash === 'publications') requestAnimationFrame(() => window.scrollTo(0,0));
    else if (anchor && hash) anchor.scrollIntoView({block:'start'});
  }
  function reposition(node, x, y) {
    node.setAttribute('transform','translate(' + x + ' ' + y + ')');
    for (const line of node.ownerSVGElement.querySelectorAll('[data-pair]')) {
      const index = line.dataset.pair.split(' ').indexOf(node.dataset.person);
      if (index < 0) continue;
      line.setAttribute('x'+(index+1), x);
      line.setAttribute('y'+(index+1), y);
    }
  }

  for (const node of persons) {
    const key = node.dataset.person;
    const svg = node.ownerSVGElement;
    const xy = () => node.transform.baseVal.getItem(0).matrix;
    node.dataset.home = xy().e + ' ' + xy().f;
    let drag = null, suppress = false;
    node.addEventListener('pointerenter', () => paint(key));
    node.addEventListener('pointerleave', () => paint(current));
    node.addEventListener('keydown', e => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        if (!e.repeat) setAuthor(key);
      }
    });
    node.addEventListener('click', e => {
      if (suppress && e.detail) { suppress = false; return; }
      setAuthor(key);
    });
    node.addEventListener('pointerdown', e => {
      if (!e.isPrimary || e.button !== 0) return;
      suppress = false;
      drag = {id:e.pointerId, x:e.clientX, y:e.clientY,
              ox:xy().e, oy:xy().f, box:node.getBBox(), scale:svg.getScreenCTM().a};
      node.setPointerCapture(e.pointerId);
    });
    node.addEventListener('pointermove', e => {
      if (!drag || e.pointerId !== drag.id) return;
      const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
      if (!suppress && Math.hypot(dx,dy) < 5) return;
      moved = suppress = true;
      reset.disabled = false;
      const area = svg.viewBox.baseVal, b = drag.box;
      const x = Math.max(4-b.x, Math.min(area.width-b.x-b.width-4, drag.ox+dx/drag.scale));
      const y = Math.max(4-b.y, Math.min(area.height-b.y-b.height-4, drag.oy+dy/drag.scale));
      reposition(node,x,y);
    });
    node.addEventListener('lostpointercapture', () => { drag = null; });
    node.addEventListener('pointercancel', () => { drag = null; });
  }
  $('#showResults').addEventListener('click', () => {
    list.scrollIntoView({block:'start'});
    $('#heading').focus({preventScroll:true});
  });
  select.addEventListener('change', () => setAuthor(select.value));
  reset.addEventListener('click', () => {
    for (const node of persons) reposition(node, ...node.dataset.home.split(' '));
    moved = false;
    setAuthor('');
    select.focus({preventScroll:true});
  });
  for (const author of all('.by')) author.addEventListener('click', e => {
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    setAuthor(author.dataset.author, true);
  });
  $('footer a[href="#top"]').addEventListener('click', e => {
    e.preventDefault();
    window.scrollTo(0,0);
    $('.identity').focus({preventScroll:true});
  });
  window.addEventListener('hashchange', navigate);
  document.documentElement.classList.add('enhanced');
  navigate();
})();
