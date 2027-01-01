// Skala subiektywna, w tysięcznych odległości. Progi z rozkładu: wykonania tej samej piosenki mają do 64,
// typowa z siedmiu najbliższych ok. 104, a para przypadkowych piosenek ok. 156.
const SKALA = [[65, 'prawie to samo'], [90, 'blisko'], [105, 'trochę'], [125, 'bardzo mało'], [Infinity, 'prawie wcale']];
const ulamek = t => (t / 1000).toLocaleString('pl', { minimumFractionDigits: 3 });
const opisOdleglosci = t => SKALA.find(([do_]) => t < do_)[1];
