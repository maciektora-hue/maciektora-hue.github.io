// Wyspa → piosenka → siedem najbliższych po wektorach słów. Dane podaje API z bazy; tu jest tylko wyświetlanie.
(() => {
  const API = 'https://piosenki-api.onrender.com/api/piosenki/';
  const $ = id => document.getElementById(id);
  const el = (tag, cls, text) => {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  };
  const button = click => {
    const b = el('button');
    b.type = 'button';
    b.addEventListener('click', click);
    return b;
  };
  const get = path => fetch(API + path).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); });
  const prosto = s => s.toLowerCase().replace(/ł/g, 'l').normalize('NFD').replace(/\p{M}/gu, '');
  const T = PO_ANGIELSKU ? {
    blad: 'The database did not answer. Try again in a moment.', szukam: 'Searching…', brak: 'Not on this island.', odleglosc: 'distance',
    legenda: 'Distance 0 means the same lyrics. The scale is subjective: ', ponizej: 'below', dalej: 'beyond that',
    liczba: n => `${n} song${n === 1 ? '' : 's'}`
  } : {
    blad: 'Baza nie odpowiedziała. Spróbuj za chwilę.', szukam: 'Szukam…', brak: 'Nie ma takiej na tej wyspie.', odleglosc: 'odległość',
    legenda: 'Odległość 0 to te same słowa. Skala jest subiektywna: ', ponizej: 'poniżej', dalej: 'dalej',
    liczba: n => `${n} ${n % 10 > 1 && n % 10 < 5 && (n % 100 < 12 || n % 100 > 14) ? 'piosenki' : 'piosenek'}`
  };

  const legenda = () => {
    const p = el('p', 'muted', T.legenda);
    p.append(SKALA.map(([do_], i) => do_ === Infinity ? `${T.dalej} ${opisOdleglosci(1e6)}.` : `${i ? '' : T.ponizej + ' '}${ulamek(do_)} ${opisOdleglosci(do_ - 1)}, `).join(''));
    return p;
  };

  let piosenki = [];
  let kolejka = 0;   // odpowiedź na starsze kliknięcie nie nadpisuje nowszej

  const pokazListe = () => {
    const szukane = prosto($('szukaj').value.trim());
    const pasuje = piosenki.filter(p => prosto(`${p.artist} ${p.title}`).includes(szukane));
    $('lista').replaceChildren(...pasuje.map(p => {
      const li = el('li'), b = button(() => szukaj(p));
      b.append(el('strong', '', p.title), ' ', el('span', '', p.artist));
      li.append(b);
      return li;
    }));
    if (!pasuje.length) $('lista').append(el('li', 'muted', T.brak));
  };

  const wybieraj = () => {
    kolejka++;
    $('krok-piosenka').hidden = false;
    $('wybor').hidden = false;
    $('wybrana').hidden = $('krok-wyniki').hidden = true;
  };

  const wynik = r => {
    const li = el('li', 'wynik');
    r.recordings.forEach(n => {
      const w = el('div', 'nagranie'), opis = el('div');
      opis.append(el('strong', '', n.title), el('span', '', n.artist));
      w.append(opis, ...n.places.map(m => el('span', 'miejsce', miejsce(m))));
      li.append(w);
    });
    const t = Math.round((1 - r.similarity) * 1000), stopien = SKALA.findIndex(([do_]) => t < do_);
    const o = el('div', 'odleglosc');
    o.append(el('strong', '', opisOdleglosci(t)), ` · ${T.odleglosc} ${ulamek(t)}`);
    o.style.setProperty('--ile', SKALA.length - stopien);
    li.append(o);
    return li;
  };

  const szukaj = p => {
    const moja = ++kolejka;
    $('wybor').hidden = true;
    $('wybrana-nazwa').replaceChildren(el('strong', '', p.title), ' ', el('span', 'muted', p.artist));
    $('wybrana').hidden = $('krok-wyniki').hidden = false;
    $('wyniki').replaceChildren(el('p', 'muted', T.szukam));
    $('krok-piosenka').scrollIntoView({ block: 'start' });
    get('podobne-slowa/' + encodeURIComponent(p.utwu_id)).then(d => {
      if (moja !== kolejka) return;
      const ol = el('ol', 'wyniki');
      ol.append(...d.results.map(wynik));
      $('wyniki').replaceChildren(ol, legenda());
      $('wyniki').focus({ preventScroll: true });
    }).catch(() => { if (moja === kolejka) $('wyniki').replaceChildren(el('p', '', T.blad)); });
  };

  $('szukaj').addEventListener('input', pokazListe);
  $('zmien').addEventListener('click', () => { wybieraj(); $('krok-piosenka').scrollIntoView({ block: 'start' }); });

  get('wyspy').then(d => {
    $('wyspy').replaceChildren(...d.islands.map(w => {
      const b = button(() => {
        $('wyspy').querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
        piosenki = w.songs;
        $('szukaj').value = '';
        pokazListe();
        wybieraj();
        $('lista').scrollTop = 0;
        $('krok-piosenka').scrollIntoView({ block: 'start' });
      });
      b.setAttribute('aria-pressed', 'false');
      b.append(miejsce(w.name), el('span', '', T.liczba(w.songs.length)));
      return b;
    }));
  }).catch(() => $('wyspy').replaceChildren(el('p', '', T.blad)));
})();
