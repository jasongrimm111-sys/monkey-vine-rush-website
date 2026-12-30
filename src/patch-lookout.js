// 2026-12-30: "clue levels" became Lookout levels (count what you spot): the sentence about Monkey Vine Rush 2 in every language, on the home page and /2
const fs = require('fs'), path = require('path'), S = {
 en: ['spot the odd thing on clue levels', 'keep count on Lookout levels'],
 es: ['encuentra lo que no encaja en los niveles de pistas', 'lleva la cuenta en los niveles de vigía'],
 fr: ['trouve l’intrus dans les niveaux indice', 'compte bien dans les niveaux d’observation'],
 de: ['finde in Hinweis-Leveln das Seltsame', 'zähl in Ausguck-Leveln genau mit'],
 pt: ['ache o que não combina nas fases de pistas', 'conte tudo nas fases de vigia'],
 it: ['trova l’intruso nei livelli indizio', 'tieni il conto nei livelli vedetta'],
 nl: ['vind wat er niet hoort in de speurlevels', 'tel goed mee in de uitkijklevels'],
 pl: ['znajdź to, co nie pasuje na poziomach z zagadką', 'licz uważnie na poziomach obserwacji'],
 sv: ['hitta det som inte hör hemma på ledtrådsnivåerna', 'håll räkningen på spaningsnivåerna'],
 ru: ['находи лишнее на уровнях с загадкой', 'веди счёт на уровнях наблюдения'],
 zh: ['在线索关卡找出不对劲的东西', '在瞭望关卡数清楚看到的东西'], 'zh-TW': ['在線索關卡找出不對勁的東西', '在瞭望關卡數清楚看到的東西'],
 ja: ['手がかりレベルでおかしなものを見つけ', '見はりレベルで数をかぞえ'], ko: ['단서 레벨에서 이상한 것을 찾고', '망보기 레벨에서 개수를 세고'],
 tr: ['ipucu seviyelerinde uymayanı bul', 'gözcü seviyelerinde gördüklerini say'], id: ['temukan yang janggal di level petunjuk', 'hitung yang kamu lihat di level pengintai'] };
let g = fs.readFileSync(path.join(__dirname, 'get2.html'), 'utf8');
for (const [l, [a, b]] of Object.entries(S)) { const f = path.join(__dirname, 'i18n', l + '.json'); let s = fs.readFileSync(f, 'utf8'); if (s.includes(a)) fs.writeFileSync(f, s = s.replace(a, b)); else if (!s.includes(b)) console.log(l, 'home not found'); if (g.includes(a)) g = g.split(a).join(b); else if (!g.includes(b)) console.log(l, '/2 not found'); }
fs.writeFileSync(path.join(__dirname, 'get2.html'), g);
