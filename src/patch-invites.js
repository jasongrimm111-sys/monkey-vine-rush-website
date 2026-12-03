// Friend invites in the privacy policy (game 489, 2026-12-03), all 16 languages: a new "Inviting friends" section after
// Leaderboards and sharing, the summary's second point, "no names or contact details" in Children, and the date.
// The section's sentences are the game's own (i18n invite-src2.js), so the site and the in-game policy say the same.
//   node src/patch-invites.js   (then node src/build.js). Safe to run twice.
const fs = require('fs'), path = require('path');
const DIR = path.join(__dirname, 'i18n'), I18N = 'C:/Users/jason/AppData/Local/Temp/claude/C--Users-jason/2c175afb-825d-4a26-a632-c27ca2fd06e5/scratchpad/i18n';
const SRC = require(path.join(I18N, 'invite-src2.js'));   // columns: en es fr de pt it nl pl sv ru zh ja ko tr id
const OC = require(path.join(I18N, '..', 'occ', 'opencc.js')), toTW = OC.Converter({ from:'cn', to:'twp' });
const COL = { en:0, es:1, fr:2, de:3, pt:4, it:5, nl:6, pl:7, sv:8, ru:9, zh:10, ja:11, ko:12, tr:13, id:14 };
const cell = (row, lang) => lang === 'zh-TW' ? toTW(row[COL.zh]) : row[COL[lang]];
const SUM2 = {
  en:"The game doesn't collect names, email addresses, locations or contact details. Friend invites only use a random number the game makes for itself.",
  es:'El juego no recoge nombres, direcciones de correo, ubicaciones ni datos de contacto. Las invitaciones de amigos solo usan un número aleatorio que crea el propio juego.',
  fr:'Le jeu ne collecte ni noms, ni adresses e-mail, ni localisations, ni coordonnées. Les invitations d’amis n’utilisent qu’un nombre aléatoire créé par le jeu lui-même.',
  de:'Das Spiel erhebt keine Namen, E-Mail-Adressen, Standorte oder Kontaktdaten. Freundeseinladungen nutzen nur eine Zufallszahl, die das Spiel selbst erzeugt.',
  pt:'O jogo não coleta nomes, e-mails, localizações nem dados de contato. Os convites para amigos só usam um número aleatório criado pelo próprio jogo.',
  it:'Il gioco non raccoglie nomi, indirizzi email, posizioni né dati di contatto. Gli inviti agli amici usano solo un numero casuale creato dal gioco stesso.',
  nl:'Het spel verzamelt geen namen, e-mailadressen, locaties of contactgegevens. Vriendenuitnodigingen gebruiken alleen een willekeurig getal dat het spel zelf maakt.',
  pl:'Gra nie zbiera imion, adresów e-mail, lokalizacji ani danych kontaktowych. Zaproszenia znajomych używają tylko losowej liczby tworzonej przez samą grę.',
  sv:'Spelet samlar inte in namn, e-postadresser, platser eller kontaktuppgifter. Vänninbjudningar använder bara ett slumptal som spelet själv skapar.',
  ru:'Игра не собирает имена, адреса электронной почты, местоположение и контактные данные. Для приглашений друзей используется только случайное число, которое создаёт сама игра.',
  zh:'游戏不收集姓名、电子邮件地址、位置或联系方式。好友邀请只使用游戏自己生成的一个随机数。',
  ja:'ゲームは名前、メールアドレス、位置情報、連絡先を収集しません。友だち招待で使うのは、ゲームが自分で作るランダムな番号だけです。',
  ko:'게임은 이름, 이메일 주소, 위치, 연락처를 수집하지 않아요. 친구 초대에는 게임이 스스로 만든 무작위 번호만 사용해요.',
  tr:'Oyun isim, e-posta adresi, konum veya iletişim bilgisi toplamaz. Arkadaş davetleri yalnızca oyunun kendisinin oluşturduğu rastgele bir sayı kullanır.',
  id:'Game ini tidak mengumpulkan nama, alamat email, lokasi, atau info kontak. Undangan teman hanya memakai angka acak yang dibuat game itu sendiri.' };
SUM2['zh-TW'] = toTW(SUM2.zh);
// "it collects no personal information" in each language's Children paragraph
const KIDS = { en:['it collects no personal information','it collects no names or contact details'], es:['no recoge información personal','no recoge nombres ni datos de contacto'],
  fr:['il ne collecte aucune information personnelle','il ne collecte ni nom ni coordonnées'], de:['es sammelt keine persönlichen Daten','es sammelt keine Namen oder Kontaktdaten'],
  pt:['ele não coleta informações pessoais','ele não coleta nomes nem dados de contato'], it:['non raccoglie informazioni personali','non raccoglie nomi né dati di contatto'],
  nl:['het verzamelt geen persoonlijke gegevens','het verzamelt geen namen of contactgegevens'], pl:['nie zbiera danych osobowych','nie zbiera imion ani danych kontaktowych'],
  sv:['det samlar inte in några personuppgifter','det samlar inte in några namn eller kontaktuppgifter'], ru:['она не собирает личные данные','она не собирает имена и контактные данные'],
  zh:['不收集任何个人信息','不收集姓名或联系方式'], 'zh-TW':['不收集任何個人資訊','不收集姓名或聯絡方式'], ja:['個人情報も集めません','名前や連絡先も集めません'],
  ko:['개인정보를 수집하지 않으며','이름이나 연락처를 수집하지 않으며'], tr:['kişisel bilgi toplamaz','ad veya iletişim bilgisi toplamaz'], id:['tidak mengumpulkan informasi pribadi','tidak mengumpulkan nama atau info kontak'] };
const CJK = new Set(['zh', 'zh-TW', 'ja']);
const problems = [];
for (const f of fs.readdirSync(DIR).filter(f => f.endsWith('.json'))){
  const lang = f.replace('.json', ''), file = path.join(DIR, f), j = JSON.parse(fs.readFileSync(file, 'utf8'));
  const join = rows => rows.map(r => cell(r, lang)).join(CJK.has(lang) ? '' : ' ');
  j.p_updated = cell(SRC[10], lang);
  j.sum_2 = SUM2[lang];
  j.invites_h = cell(SRC[0], lang);
  j.invites = `<p>${join(SRC.slice(1, 4))}</p><p>${join(SRC.slice(4, 10))}</p>`;
  const [a, b] = KIDS[lang];
  if (j.children.includes(a)) j.children = j.children.split(a).join(b); else if (!j.children.includes(b)) problems.push(`${lang}: Children paragraph lacks "${a}"`);
  fs.writeFileSync(file, JSON.stringify(j, null, 2) + '\n');
}
const T = path.join(__dirname, 'privacy.html'); let t = fs.readFileSync(T, 'utf8');
if (!t.includes('{{invites}}')) t = t.replace('    {{boards}}\n', '    {{boards}}\n\n    <h2>{{invites_h}}</h2>\n    {{invites}}\n');
if (!t.includes('{{invites}}')) problems.push('template: no place for the section');
fs.writeFileSync(T, t);
console.log(problems.length ? 'PROBLEMS:\n' + problems.join('\n') : 'all 16 languages updated');
