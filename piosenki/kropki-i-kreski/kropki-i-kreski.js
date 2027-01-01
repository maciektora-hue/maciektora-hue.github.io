// Kropka = nagranie, koło = miejsce na mapie brzmienia, kreska = bliskie słowa. Dane z bazy przez API; układ jest schematem.
(() => {
  const API = 'https://piosenki-api.onrender.com/api/piosenki/mapa-slow';
  const $ = id => document.getElementById(id);
  const el = (tag, cls, text) => {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  };
  const svg = (tag, atr, rodzic) => {
    const e = document.createElementNS('http://www.w3.org/2000/svg', tag);
    Object.entries(atr).forEach(([k, v]) => e.setAttribute(k, v));
    rodzic.append(e);
    return e;
  };
  const prosto = s => s.toLowerCase().replace(/ł/g, 'l').normalize('NFD').replace(/\p{M}/gu, '');

  const R = 268, ODSTEP = 9, NA_KRZYZ = 15.5;   // promień kręgu wysp, gęstość kół, odstęp kropek na mostach
  const KATY = { 'Wyspa Ruchu': -90, 'Wyspa Głębi': 150, 'Wyspa Światła': 30 };
  const KOLORY = { 'Wyspa Głębi': '#3987e5', 'Wyspa Światła': '#c98500', 'Wyspa Ruchu': '#d55181', 'Strefa przejściowa': '#7f9086', 'Peryferia': '#7f9086' };
  const kolor = m => KOLORY[m] || '#b9c4bd';
  const MOSTY = { 'Most Głębia-Ruch': ['Wyspa Głębi', 'Wyspa Ruchu'], 'Most Światło-Ruch': ['Wyspa Ruchu', 'Wyspa Światła'], 'Most Głębia-Światło': ['Wyspa Światła', 'Wyspa Głębi'] };
  const NAZWY = { 'Wyspa Ruchu': 'Ruch', 'Wyspa Głębi': 'Głębia', 'Wyspa Światła': 'Światło' };
  const MIEJSCA_EN = {
    'Wyspa Ruchu': 'Motion island', 'Wyspa Głębi': 'Depth island', 'Wyspa Światła': 'Light island',
    'Most Głębia-Ruch': 'Depth ↔ Motion bridge', 'Most Światło-Ruch': 'Light ↔ Motion bridge', 'Most Głębia-Światło': 'Depth ↔ Light bridge',
    'Strefa przejściowa': 'Transition zone', 'Peryferia': 'Periphery', 'Ruch': 'Motion', 'Głębia': 'Depth', 'Światło': 'Light'
  };
  const miejsce = m => PO_ANGIELSKU && MIEJSCA_EN[m] || m;
  const T = PO_ANGIELSKU ? {
    prog: (d, n) => `Lyrics distance below ${d}: ${n.toLocaleString('en')} lines`,
    wroc: 'Show all lines', brak: 'Not on this map.', blad: 'The database did not answer. Try again in a moment.'
  } : {
    prog: (d, n) => `Odległość słów poniżej ${d}: ${n.toLocaleString('pl')} kresek`,
    wroc: 'Pokaż wszystkie kreski', brak: 'Nie ma takiej na mapie.', blad: 'Baza nie odpowiedziała. Spróbuj za chwilę.'
  };
  const rad = k => k * Math.PI / 180;

  const uloz = piosenki => {
    const grupy = {};
    piosenki.forEach(p => (grupy[p.miejsce] ??= []).push(p));
    const promien = m => ODSTEP * Math.sqrt((grupy[m] || []).length);
    const kolo = (m, x, y) => (grupy[m] || []).forEach((p, i) => {
      const r = ODSTEP * Math.sqrt(i + .5), k = i * 2.39996;   // kąt złoty: kropki wypełniają koło równo
      p.x = x + r * Math.cos(k); p.y = y + r * Math.sin(k);
    });
    kolo('Strefa przejściowa', 0, 0);
    const podpisy = [[miejsce('Strefa przejściowa'), 0, promien('Strefa przejściowa') + 34, 'cichy']];
    for (const [m, kat] of Object.entries(KATY)) {
      const x = R * Math.cos(rad(kat)), y = R * Math.sin(rad(kat));
      kolo(m, x, y);
      podpisy.push([miejsce(NAZWY[m]), x, kat < 0 ? y - promien(m) - 14 : y + promien(m) + 32, '']);
    }
    for (const [m, [a, b]] of Object.entries(MOSTY)) {
      const g = grupy[m] || [], wycinek = w => (promien(w) + 20) / R * 180 / Math.PI;
      const od = KATY[a] + wycinek(a), ile = ((KATY[b] - KATY[a]) % 360 + 360) % 360 - wycinek(a) - wycinek(b);
      const rzedy = Math.max(1, Math.ceil(g.length * NA_KRZYZ / (rad(ile) * R))), wRzedzie = Math.ceil(g.length / rzedy);
      g.forEach((p, i) => {
        const r = R + (i % rzedy - (rzedy - 1) / 2) * NA_KRZYZ, k = rad(od + ile * (Math.floor(i / rzedy) + .5) / wRzedzie);
        p.x = r * Math.cos(k); p.y = r * Math.sin(k);
      });
    }
    // Peryferia idą brzegiem: w każdym kierunku tuż za tym, co leży najdalej, i zawsze poza kręgiem wysp.
    const brzeg = piosenki.filter(p => p.miejsce !== 'Peryferia').map(p => [p.x, p.y]);
    podpisy.forEach(([t, x, y]) => [-1, 0, 1].forEach(i => brzeg.push([x + i * t.length * 6, y - 8])));
    const daleko = k => Math.max(...brzeg.map(([x, y]) => {
      const wzdluz = x * Math.cos(k) + y * Math.sin(k), obok = Math.abs(y * Math.cos(k) - x * Math.sin(k));
      return wzdluz > 0 && obok < 34 ? wzdluz : R;
    })) + 32;
    const obwod = Array.from({ length: 361 }, (_, i) => { const r = daleko(rad(i)); return [r * Math.cos(rad(i)), r * Math.sin(rad(i))]; });
    const droga = [0];
    obwod.slice(1).forEach(([x, y], i) => droga.push(droga[i] + Math.hypot(x - obwod[i][0], y - obwod[i][1])));
    (grupy.Peryferia || []).forEach((p, i, g) => {
      const cel = droga[360] * i / g.length, j = Math.max(1, droga.findIndex(d => d >= cel));
      const t = (cel - droga[j - 1]) / (droga[j] - droga[j - 1] || 1);
      p.x = obwod[j - 1][0] + t * (obwod[j][0] - obwod[j - 1][0]); p.y = obwod[j - 1][1] + t * (obwod[j][1] - obwod[j - 1][1]);
    });
    return podpisy;
  };

  const start = dane => {
    const piosenki = dane.songs.map(([tytul, wykonawca, miejsce, slowa], i) => ({ i, tytul, wykonawca, miejsce, slowa }));
    const podpisy = uloz(piosenki), rys = $('rysunek');
    const xs = piosenki.map(p => p.x), ys = piosenki.map(p => p.y), M = 16;
    const lewo = Math.min(...xs) - M, gora = Math.min(...ys) - M;
    rys.setAttribute('viewBox', [lewo, gora, Math.max(...xs) + M - lewo, Math.max(...ys) + M - gora].map(Math.round).join(' '));
    const kreski = svg('path', { id: 'kreski' }, rys), wybrane = svg('path', { id: 'wybrane' }, rys), warstwa = svg('g', { id: 'kropki' }, rys);
    piosenki.forEach(p => { p.kropka = svg('circle', { cx: p.x.toFixed(1), cy: p.y.toFixed(1), r: 6, fill: kolor(p.miejsce) }, warstwa); });
    podpisy.forEach(([t, x, y, cls]) => { svg('text', { x, y, class: cls }, rys).textContent = t; });

    // Pary dotyczą słów, a jedne słowa może mieć kilka nagrań.
    const nagrania = [];
    piosenki.forEach(p => (nagrania[p.slowa] ??= []).push(p));
    const pary = [];
    nagrania.forEach(n => n.forEach((a, i) => n.slice(i + 1).forEach(b => pary.push([a, b, 0]))));
    dane.pairs.forEach(([a, b, d]) => nagrania[a].forEach(x => nagrania[b].forEach(y => pary.push([x, y, d]))));
    const sasiedzi = piosenki.map(() => []);
    pary.forEach(([a, b, d]) => { sasiedzi[a.i].push([b, d]); sasiedzi[b.i].push([a, d]); });
    sasiedzi.forEach(s => s.sort((a, b) => a[1] - b[1]));

    const linia = ([a, b]) => `M${a.x.toFixed(1)} ${a.y.toFixed(1)}L${b.x.toFixed(1)} ${b.y.toFixed(1)}`;
    const rysuj = () => {
      const prog = +$('prog').value, widac = pary.filter(p => p[2] < prog);
      kreski.setAttribute('d', widac.map(linia).join(''));
      kreski.setAttribute('stroke-opacity', Math.min(.55, 9 / Math.sqrt(widac.length + 1)).toFixed(2));
      $('opis-progu').textContent = T.prog(ulamek(prog), widac.length);
    };

    const pozycja = (p, d) => {
      const li = el('li'), b = el('button'), nazwa = el('div'), znak = el('i', 'kolor');
      b.type = 'button';
      znak.style.background = kolor(p.miejsce);
      nazwa.append(znak, el('strong', '', p.tytul), ' ', el('span', '', p.wykonawca));
      b.append(nazwa, el('span', '', miejsce(p.miejsce) + (d == null ? '' : ` · ${opisOdleglosci(d)} ${ulamek(d)}`)));
      b.addEventListener('click', () => wybierz(p));
      li.append(b);
      return li;
    };

    const pusto = $('wybrana').innerHTML;
    const wybierz = p => {
      piosenki.forEach(x => x.kropka.classList.remove('wazna', 'srodek'));
      $('szukaj').value = '';
      $('trafienia').replaceChildren();
      rys.classList.toggle('skupienie', !!p);
      if (!p) { wybrane.removeAttribute('d'); $('wybrana').innerHTML = pusto; return; }
      const bliscy = sasiedzi[p.i].slice(0, 7);
      p.kropka.classList.add('wazna', 'srodek');
      bliscy.forEach(([b]) => b.kropka.classList.add('wazna'));
      wybrane.setAttribute('d', bliscy.map(([b]) => linia([p, b])).join(''));
      const glowa = el('div', 'note naglowek'), nazwa = el('div'), znak = el('i', 'kolor'), wroc = el('button', '', T.wroc);
      znak.style.background = kolor(p.miejsce);
      nazwa.append(znak, el('strong', '', p.tytul), ` ${p.wykonawca} `, el('span', 'opis', `· ${miejsce(p.miejsce)}`));
      wroc.type = 'button';
      wroc.addEventListener('click', () => wybierz(null));
      glowa.append(nazwa, wroc);
      const lista = el('ul', 'lista');
      lista.append(...bliscy.map(([b, d]) => pozycja(b, d)));
      $('wybrana').replaceChildren(glowa, lista);
    };

    // Kropki są małe, więc liczy się najbliższa w zasięgu palca.
    const trafiona = e => {
      const m = rys.getScreenCTM(), x = (e.clientX - m.e) / m.a, y = (e.clientY - m.f) / m.d;
      let naj = null, ile = 18 / m.a;
      piosenki.forEach(p => { const d = Math.hypot(p.x - x, p.y - y); if (d < ile) { ile = d; naj = p; } });
      return naj;
    };
    rys.addEventListener('click', e => wybierz(trafiona(e)));
    rys.addEventListener('pointermove', e => {
      const p = e.pointerType === 'mouse' ? trafiona(e) : null, d = $('dymek');
      d.hidden = !p;
      if (!p) return;
      d.replaceChildren(el('strong', '', p.tytul), el('br'), p.wykonawca);
      d.style.left = Math.min(e.clientX + 14, innerWidth - 280) + 'px';
      d.style.top = e.clientY + 16 + 'px';
    });
    rys.addEventListener('pointerleave', () => { $('dymek').hidden = true; });
    $('prog').addEventListener('input', () => { wybierz(null); rysuj(); });
    $('szukaj').addEventListener('input', () => {
      const s = prosto($('szukaj').value.trim());
      const ok = s.length < 2 ? [] : piosenki.filter(p => prosto(`${p.wykonawca} ${p.tytul}`).includes(s)).slice(0, 6);
      $('trafienia').replaceChildren(...ok.map(p => pozycja(p)));
      if (s.length > 1 && !ok.length) $('trafienia').append(el('li', 'muted', T.brak));
    });
    $('prog').disabled = $('szukaj').disabled = false;
    rysuj();
  };

  fetch(API).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }).then(start)
    .catch(e => { console.error(e); $('opis-progu').textContent = T.blad; });
})();
