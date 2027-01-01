// Skala subiektywna, w tysięcznych odległości. Progi z rozkładu: wykonania tej samej piosenki mają do 64,
// typowa z siedmiu najbliższych ok. 104, a para przypadkowych piosenek ok. 156.
const PO_ANGIELSKU = document.documentElement.lang === 'en';
const SKALA = [[65, 'prawie to samo', 'almost the same'], [90, 'blisko', 'close'], [105, 'trochę', 'a little'], [125, 'bardzo mało', 'very little'], [Infinity, 'prawie wcale', 'hardly at all']];
const ulamek = t => (t / 1000).toLocaleString(PO_ANGIELSKU ? 'en' : 'pl', { minimumFractionDigits: 3 });
const opisOdleglosci = t => SKALA.find(([do_]) => t < do_)[PO_ANGIELSKU ? 2 : 1];
