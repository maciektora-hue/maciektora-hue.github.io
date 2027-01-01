// Przykłady pytań i podobne fragmenty. Dane podaje API z bazy; tu jest tylko wyświetlanie.
(() => {
  const API = 'https://piosenki-api.onrender.com/api/rag/';
  const en = document.documentElement.lang === 'en';
  const T = en ? {
    wait: 'Searching…', fail: 'The database did not answer. Try again in a moment.',
    found: 'Closest passages', like: 'Passages from other texts similar to:', more: 'Similar passages',
    back: '← back to the results', open: 'Read in the text', sim: 'similarity', none: 'Nothing similar in other texts.',
    trap: 'A trick question: the texts do not contain the answer. Vectors always return something, so look at what, and not at the fact that they did.'
  } : {
    wait: 'Szukam…', fail: 'Baza nie odpowiedziała. Spróbuj za chwilę.',
    found: 'Najbliższe fragmenty', like: 'Fragmenty innych tekstów podobne do:', more: 'Podobne fragmenty',
    back: '← wróć do wyników', open: 'Czytaj w tekście', sim: 'podobieństwo', none: 'Nic podobnego w innych tekstach.',
    trap: 'Podchwytliwe: odpowiedzi w tekstach nie ma. Wektory zawsze coś zwrócą, więc patrz, co zwróciły, a nie że zwróciły.'
  };
  const list = document.getElementById('lista-pytan'), out = document.getElementById('wyniki-pytan');
  const el = (tag, cls, text) => {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  };
  const button = (cls, text, click) => {
    const b = el('button', cls, text);
    b.type = 'button';
    b.addEventListener('click', click);
    return b;
  };
  const get = path => fetch(API + path).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); });
  let asked = null;   // otwarte pytanie; wyniki stoją tuż pod nim
  const focus = () => { out.focus({ preventScroll: true }); asked.scrollIntoView({ block: 'start' }); };
  let turn = 0;   // odpowiedź na starsze kliknięcie nie nadpisuje nowszej

  const card = (f, i, back) => {
    const c = el('article', 'wynik'), path = f.heading_path;
    c.append(el('div', 'wynik-tekst', `${i}. ${path[0]}`));
    if (path.length > 1) c.append(el('div', 'wynik-sekcja', path.slice(1).join(' › ')));
    c.append(el('p', '', f.excerpt));
    const row = el('div', 'wynik-dol'), a = el('a', '', T.open);
    a.href = f.url;
    row.append(a, button('podobne', T.more, () => show('podobne/' + f.chunk_id, back)),
      el('span', '', `${T.sim} ${f.similarity.toFixed(3).replace('.', en ? '.' : ',')}`));
    c.append(row);
    return c;
  };

  const draw = (d, back) => {
    const self = () => { turn++; draw(d, back); focus(); };
    out.replaceChildren();
    if (back) out.append(button('podobne', T.back, back));
    out.append(el('p', 'wyniki-tytul', d.source ? `${T.like} ${d.source.heading_path.at(-1)}` : `${T.found}: ${d.question}`));
    if (d.source) out.append(el('p', 'cytat', d.source.excerpt));
    if (d.has_answer === false) out.append(el('p', 'flow', T.trap));
    if (!d.results.length) out.append(el('p', '', T.none));
    d.results.forEach((f, i) => out.append(card(f, i + 1, self)));
  };

  const show = (path, back) => {
    const mine = ++turn;
    out.replaceChildren(el('p', '', T.wait));
    focus();
    get(path).then(d => { if (mine === turn) { draw(d, back); focus(); } })
      .catch(() => {
        if (mine !== turn) return;
        out.replaceChildren(el('p', '', T.fail));
        if (back) out.append(button('podobne', T.back, back));
      });
  };

  get('pytania?lang=' + (en ? 'en' : 'pl')).then(d => {
    list.replaceChildren(...d.questions.map(q => {
      const b = button('pytanie', q.question, () => {
        const close = asked === b;
        if (asked) asked.setAttribute('aria-expanded', 'false');
        asked = close ? null : b;
        if (close) { turn++; out.remove(); return; }
        b.setAttribute('aria-expanded', 'true');
        b.after(out);
        show('pytania/' + q.question_id, null);
      });
      b.setAttribute('aria-expanded', 'false');
      return b;
    }));
  }).catch(() => list.replaceChildren(el('p', '', T.fail)));
})();
