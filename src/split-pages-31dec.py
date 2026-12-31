# 2026-12-31 (user): the home page only highlights the two games; each game has its own page. RUN ONCE (it splits home.html).
import json, re
L = 'en es fr de pt it nl pl sv ru zh zh-TW ja ko tr id'.split()
T = {
 'h2_title': ['Monkey Vine Rush 2 and Monkey Vine Rush · Free games for all ages', 'Monkey Vine Rush 2 y Monkey Vine Rush · Juegos gratis para todas las edades', 'Monkey Vine Rush 2 et Monkey Vine Rush · Jeux gratuits pour tous les âges', 'Monkey Vine Rush 2 und Monkey Vine Rush · Kostenlose Spiele für jedes Alter', 'Monkey Vine Rush 2 e Monkey Vine Rush · Jogos grátis para todas as idades', 'Monkey Vine Rush 2 e Monkey Vine Rush · Giochi gratis per tutte le età', 'Monkey Vine Rush 2 en Monkey Vine Rush · Gratis games voor alle leeftijden', 'Monkey Vine Rush 2 i Monkey Vine Rush · Darmowe gry dla każdego', 'Monkey Vine Rush 2 och Monkey Vine Rush · Gratis spel för alla åldrar', 'Monkey Vine Rush 2 и Monkey Vine Rush · Бесплатные игры для всех возрастов', 'Monkey Vine Rush 2 和 Monkey Vine Rush · 老少皆宜的免费游戏', 'Monkey Vine Rush 2 和 Monkey Vine Rush · 老少皆宜的免費遊戲', 'Monkey Vine Rush 2 と Monkey Vine Rush · みんなで楽しめる無料ゲーム', 'Monkey Vine Rush 2, Monkey Vine Rush · 모두를 위한 무료 게임', 'Monkey Vine Rush 2 ve Monkey Vine Rush · Her yaşa uygun ücretsiz oyunlar', 'Monkey Vine Rush 2 dan Monkey Vine Rush · Game gratis untuk segala usia'],
 'q1h': ['Run for it!', '¡A correr!', 'Cours !', 'Lauf los!', 'Corra!', 'Corri!', 'Rennen!', 'Biegnij!', 'Spring!', 'Беги!', '快跑！', '快跑！', '走れ！', '달려!', 'Koş!', 'Lari!'],
 'q1p': ['Swipe left and right to change lanes, up to jump and down to slide. Grab a vine to swing across the gaps.', 'Desliza a los lados para cambiar de carril, hacia arriba para saltar y hacia abajo para deslizarte. Agarra una liana para cruzar los huecos.', 'Glisse à gauche ou à droite pour changer de voie, vers le haut pour sauter et vers le bas pour glisser. Attrape une liane pour franchir les trous.', 'Wische zur Seite, um die Spur zu wechseln, nach oben zum Springen und nach unten zum Rutschen. Greif dir eine Liane, um Lücken zu überqueren.', 'Deslize para os lados para mudar de faixa, para cima para pular e para baixo para escorregar. Agarre um cipó para atravessar os buracos.', 'Scorri di lato per cambiare corsia, in alto per saltare e in basso per scivolare. Afferra una liana per superare i vuoti.', 'Veeg opzij om van baan te wisselen, omhoog om te springen en omlaag om te glijden. Pak een liaan om over de gaten te slingeren.', 'Przesuń w bok, by zmienić tor, w górę, by skoczyć, i w dół, by się ślizgać. Złap lianę, by przelecieć nad przepaścią.', 'Svep åt sidan för att byta fil, uppåt för att hoppa och nedåt för att glida. Ta tag i en lian för att komma över gapen.', 'Проводи вбок, чтобы сменить дорожку, вверх, чтобы прыгнуть, и вниз, чтобы скользить. Хватайся за лиану, чтобы перелететь пропасть.', '左右滑动换道，上滑跳跃，下滑滑行。抓住藤蔓，荡过缺口。', '左右滑動換道，上滑跳躍，下滑滑行。抓住藤蔓，盪過缺口。', '左右スワイプでレーン移動、上でジャンプ、下でスライド。ツルにつかまって谷を越えよう。', '좌우로 밀어 길을 바꾸고, 위로 밀어 점프, 아래로 밀어 슬라이드. 덩굴을 잡고 틈을 건너세요.', 'Şerit değiştirmek için yana, zıplamak için yukarı, kaymak için aşağı kaydır. Boşlukları geçmek için bir sarmaşık yakala.', 'Geser ke samping untuk pindah jalur, ke atas untuk melompat, dan ke bawah untuk meluncur. Raih sulur untuk melewati celah.'],
 'q2h': ['Ride the rapids', 'Baja por los rápidos', 'Descends les rapides', 'Reite die Stromschnellen', 'Desça as corredeiras', 'Scendi lungo le rapide', 'Trotseer de stroomversnellingen', 'Spłyń rwącą rzeką', 'Åk nerför forsarna', 'Сплавься по порогам', '激流漂流', '激流泛舟', '急流を下れ', '급류 타기', 'Akıntıda kay', 'Arungi jeram'],
 'q2p': ['Race downriver on a raft, fly along zip wires and take off with rocket power-ups. No two worlds play the same.', 'Baja el río en balsa, vuela en tirolina y despega con cohetes. Cada mundo se juega de una forma distinta.', 'Descends la rivière en radeau, file en tyrolienne et décolle avec des fusées. Chaque monde se joue différemment.', 'Rase mit dem Floß den Fluss hinab, saus an Seilrutschen entlang und heb mit Raketen ab. Jede Welt spielt sich anders.', 'Desça o rio de balsa, voe de tirolesa e decole com foguetes. Cada mundo tem o seu jeito de jogar.', 'Scendi il fiume in zattera, vola con la zipline e decolla con i razzi. Ogni mondo si gioca in modo diverso.', 'Vaar op een vlot de rivier af, vlieg langs kabelbanen en stijg op met raketten. Elke wereld speelt anders.', 'Spływaj tratwą, pędź na tyrolce i startuj z rakietami. W każdym świecie gra się inaczej.', 'Fara nerför floden på en flotte, flyg fram på linbanor och lyft med raketer. Varje värld spelas på sitt sätt.', 'Мчись по реке на плоту, лети по канатной дороге и взлетай на ракете. В каждом мире играется по-своему.', '乘木筏冲下急流，沿滑索飞驰，用火箭道具一飞冲天。每个世界玩法各不相同。', '乘木筏衝下急流，沿滑索飛馳，用火箭道具一飛沖天。每個世界玩法各不相同。', 'いかだで川を下り、ジップラインで飛び、ロケットで飛び立とう。世界ごとに遊び方が変わります。', '뗏목으로 강을 내려가고, 집라인을 타고, 로켓으로 날아오르세요. 세계마다 플레이가 다릅니다.', 'Salla nehirden in, zipline ile uç, roketlerle havalan. Her dünyanın oynanışı farklı.', 'Susuri sungai dengan rakit, melaju di zip line, dan terbang dengan roket. Setiap dunia punya cara main sendiri.'],
 'q3h': ['Giant bosses', 'Jefes gigantes', 'Des boss géants', 'Riesige Bosse', 'Chefões gigantes', 'Boss giganti', 'Gigantische bazen', 'Wielcy bossowie', 'Jättelika bossar', 'Огромные боссы', '巨型首领', '巨型首領', '巨大ボス', '거대한 보스', 'Dev patronlar', 'Bos raksasa'],
 'q3p': ['Every world has its own boss. Dodge the attacks, collect bananas and throw them back to win.', 'Cada mundo tiene su propio jefe. Esquiva los ataques, recoge plátanos y lánzaselos para ganar.', 'Chaque monde a son boss. Esquive les attaques, ramasse des bananes et lance-les pour gagner.', 'Jede Welt hat ihren eigenen Boss. Weich den Angriffen aus, sammle Bananen und wirf sie zurück, um zu gewinnen.', 'Cada mundo tem o seu chefão. Desvie dos ataques, junte bananas e jogue nele para vencer.', 'Ogni mondo ha il suo boss. Schiva gli attacchi, raccogli banane e lanciagliele per vincere.', 'Elke wereld heeft een eigen baas. Ontwijk de aanvallen, verzamel bananen en gooi ze terug om te winnen.', 'Każdy świat ma swojego bossa. Unikaj ataków, zbieraj banany i rzucaj nimi, by wygrać.', 'Varje värld har sin egen boss. Undvik attackerna, samla bananer och kasta tillbaka dem för att vinna.', 'В каждом мире свой босс. Уворачивайся от атак, собирай бананы и бросай их в ответ, чтобы победить.', '每个世界都有自己的首领。躲开攻击，收集香蕉，扔回去赢得胜利。', '每個世界都有自己的首領。躲開攻擊，收集香蕉，丟回去贏得勝利。', '世界ごとにボスが登場。攻撃をよけ、バナナを集めて投げ返せば勝利！', '세계마다 보스가 있어요. 공격을 피하고 바나나를 모아 되던져 이기세요.', 'Her dünyanın kendi patronu var. Saldırılardan kaç, muz topla ve geri fırlatarak kazan.', 'Setiap dunia punya bosnya sendiri. Hindari serangan, kumpulkan pisang, lalu lempar balik untuk menang.'],
 'q4h': ['Dress up your way', 'Vístete a tu manera', 'Habille-toi comme tu veux', 'Dein eigener Look', 'Vista-se do seu jeito', 'Vestiti come vuoi', 'Kies je eigen look', 'Ubierz się po swojemu', 'Klä dig som du vill', 'Наряжайся как хочешь', '随心换装', '隨心換裝', '好きな服で着せ替え', '내 마음대로 꾸미기', 'Tarzını yarat', 'Berdandan sesukamu'],
 'q4p': ['Unlock new characters, outfits, hats and trails with the coins you earn by playing.', 'Desbloquea personajes, trajes, sombreros y estelas con las monedas que ganas jugando.', 'Débloque des personnages, des tenues, des chapeaux et des traînées avec les pièces gagnées en jouant.', 'Schalte neue Figuren, Outfits, Hüte und Spuren mit Münzen frei, die du beim Spielen verdienst.', 'Desbloqueie personagens, roupas, chapéus e rastros com as moedas que ganha jogando.', 'Sblocca personaggi, costumi, cappelli e scie con le monete che guadagni giocando.', 'Speel nieuwe personages, outfits, hoeden en sporen vrij met de munten die je verdient.', 'Odblokuj postacie, stroje, czapki i smugi za monety zdobyte w grze.', 'Lås upp figurer, kläder, hattar och spår med mynten du tjänar när du spelar.', 'Открывай персонажей, наряды, шляпы и следы за монеты, заработанные в игре.', '用玩游戏赚到的金币，解锁新角色、服装、帽子和拖尾。', '用玩遊戲賺到的金幣，解鎖新角色、服裝、帽子和拖尾。', '遊んで集めたコインで、キャラクター、衣装、帽子、軌跡を手に入れよう。', '플레이하며 모은 코인으로 캐릭터, 의상, 모자, 트레일을 잠금 해제하세요.', 'Oynayarak kazandığın paralarla yeni karakterler, kıyafetler, şapkalar ve izler aç.', 'Buka karakter, kostum, topi, dan jejak baru dengan koin yang kamu dapat dari bermain.'],
 'q5h': ['24 worlds to explore', '24 mundos por explorar', '24 mondes à explorer', '24 Welten zu entdecken', '24 mundos para explorar', '24 mondi da esplorare', '24 werelden om te ontdekken', '24 światy do odkrycia', '24 världar att utforska', '24 мира для исследования', '24 个世界等你探索', '24 個世界等你探索', '24の世界を冒険しよう', '탐험할 24개의 세계', 'Keşfedilecek 24 dünya', '24 dunia untuk dijelajahi'],
}
for i, l in enumerate(L):
    p = f'src/i18n/{l}.json'; d = json.load(open(p, encoding='utf8'))
    for k, v in T.items():
        assert len(v) == 16, k
        d[k] = v[i]
    open(p, 'w', encoding='utf8', newline='\n').write(json.dumps(d, ensure_ascii=False, indent=2) + '\n')

h = open('src/home.html', encoding='utf8').read()
ix = lambda s: h.index(s)
pick0, two0, one0, feat0 = ix('  <section class="pick"'), ix('  <section class="g2"'), ix('  <section class="hero one"'), ix('  <section class="block" id="features">')
fam0, fin0, main1 = ix('  <section class="block family"'), ix('  <section class="final">'), ix('</main>')
head, foot = h[:pick0], h[main1:]
s0 = foot.index('  // the trailer plays silently'); s1 = foot.index('})();\n</script>\n{{langScript}}')
foot_plain = foot[:s0] + foot[s1:]      # pages without the first game's trailer do not need its player
pick, two, one, feats, fam, fin = h[pick0:two0], h[two0:one0], h[one0:feat0], h[feat0:fam0], h[fam0:fin0], h[fin0:main1]

# home: the two games, and nothing that repeats their pages
pick = pick.replace('href="#vine-rush-2"', 'href="{{base}}vine-rush-2/"').replace('href="#vine-rush"', 'href="{{base}}vine-rush/"')
hh = head.replace('{{meta_title}}', '{{h2_title}}').replace('{{meta_desc}}', '{{pick_p}} {{g2_how}}. {{g1_how}}.').replace('{{og_title}}', '{{h2_title}}').replace('{{og_desc}}', '{{pick_p}}')
open('src/home.html', 'w', encoding='utf8', newline='\n').write(hh + pick + fam + foot_plain)

# the first game's page
one = one.replace('id="vine-rush" ', '', 1).replace('<h2 class="title" id="oneh">', '<h1 class="title" id="oneh">')
j = one.index('</h2>', one.index('<h1 class="title"')); one = one[:j] + '</h1>' + one[j + 5:]
other = lambda pic, name, how, to: f'''  <section class="other"><div class="wrap"><a class="game {'two' if to.endswith('2/') else 'first'}" href="{{{{base}}}}{to}"><span class="game-pic"><img src="/img/{pic}" alt="" width="1200" height="675" loading="lazy"></span><span class="game-in"><b class="gname" translate="no">{name}</b><span class="ghow">{how}</span><span class="gmore">{{{{see_more}}}}</span></span></a></div></section>

'''
fin1 = fin.replace('<div class="icons2"><img src="/2/img/icon-336.webp" alt="Monkey Vine Rush 2" width="140" height="140" loading="lazy">', '<div class="icons2">')
a = fin1.index('    <div class="cta-final">'); b = fin1.index('\n', a)
fin1 = fin1[:a] + '    <div class="cta-final"><a class="badge-link" href="https://apps.apple.com/app/id6825472830"><img src="/img/app-store-badge.svg" alt="{{badge_alt}}" width="186" height="62"></a>\n    {{googlePlay}}</div>' + fin1[b:]
open('src/vine-rush.html', 'w', encoding='utf8', newline='\n').write(head + one + feats.replace('Monkey Vine Rush · {{feat_eyebrow}}', '{{feat_eyebrow}}') + fam + fin1 + other('pick2.webp?v=2', 'Monkey <b>Vine Rush</b> 2', '{{g2_how}}', 'vine-rush-2/') + foot)

# the second game's page
two = two.replace('<p class="gname big" translate="no">Monkey <b>Vine Rush</b> <i>2</i></p>\n        <h2 id="g2h">{{g2_big}}</h2>', '<h1 class="gname big" id="g2h" translate="no">Monkey <b>Vine Rush</b> <i>2</i></h1>\n        <h2>{{g2_big}}</h2>').replace(' id="vine-rush-2"', ' id="top2"')
a = two.index('        <a class="gmore"'); two = two[:a] + two[two.index('\n', a) + 1:]
stats = '''  <div class="stats s2">
    <div class="wrap">
      <div class="stat"><b>{{num_1200}}</b><span>{{stat_levels}}</span></div>
      <div class="stat"><b>24</b><span>{{stat_worlds}}</span></div>
      <div class="stat"><b>120</b><span>{{stat_bosses}}</span></div>
    </div>
  </div>

'''
W = 'Jungle Canopy|Frosty Peaks|Volcano Ridge|Cosmic Grove|Sunny Shores|Bamboo Valley|Desert Dunes|Haunted Hollow|Candy Kingdom|Coral Reef|Glowcap Forest|Autumn Woods|Blossom Hills|Thunder Peaks|Crystal Caverns|Bayou Swamp|Sky Islands|Neon City Park|Ancient Ruins|Aurora Tundra|Toxic Wasteland|Savanna Sunset|Dream Garden|Banana Paradise'.split('|')
f = lambda n, img, bg: f'''      <article class="f2 reveal {'flip' if n % 2 == 0 else ''}" style="background-image:url(/img/two/{bg}.webp)"><div class="f2t"><h2>{{{{q{n}h}}}}</h2><p>{{{{q{n}p}}}}</p></div><div class="f2p"><img src="/img/two/{img}.webp" alt="" width="540" height="960" loading="lazy"></div></article>
'''
page2 = stats + '  <section class="f2s"><div class="wrap">\n' + f(1, 's-run', 'w0') + f(2, 's-raft', 'w4') + f(3, 's-boss', 'w2') + f(4, 's-locker', 'w8') + '''    </div></section>

  <section class="worlds2"><div class="wrap"><h2 class="reveal">{{q5h}}</h2></div><div class="wgrid wrap">
''' + '\n'.join(f'    <figure class="reveal"><img src="/img/two/w{i}.webp" alt="{n}" width="800" height="388" loading="lazy"></figure>' for i, n in enumerate(W)) + '''
  </div></section>

'''
fin2 = '''  <section class="final two">
    <div class="icons2"><img src="/2/img/icon-336.webp" alt="Monkey Vine Rush 2" width="140" height="140" loading="lazy"></div>
    <h2>{{q1h}}</h2>
    <p>{{pick_p2}}</p>
    <div class="gstores c">{{stores2}}</div>
  </section>

'''.replace('    <p>{{pick_p2}}</p>\n', '')
h2 = head.replace('{{meta_title}}', 'Monkey Vine Rush 2 · {{g2_how}}').replace('{{meta_desc}}', '{{g2_big}} {{g2_p}}').replace('{{og_title}}', 'Monkey Vine Rush 2 · {{g2_how}}').replace('{{og_desc}}', '{{g2_big}} {{g2_p}}').replace('https://monkeyvinerush.com/img/og.jpg', 'https://monkeyvinerush.com/2/img/og.jpg').replace('<meta name="apple-itunes-app" content="app-id=6825472830">\n', '').replace('/img/pick2.webp?v=2">', '/img/g2-bg.webp?v=2">')
open('src/vine-rush-2.html', 'w', encoding='utf8', newline='\n').write(h2 + two + page2 + fam + fin2 + other('pick1.webp?v=2', 'Monkey <b>Vine Rush</b>', '{{g1_how}}', 'vine-rush/') + foot_plain)

s = open('src/build.js', encoding='utf8').read()
s = s.replace("['home.html', ''], ", "['home.html', ''], ['vine-rush-2.html', 'vine-rush-2/'], ['vine-rush.html', 'vine-rush/'], ", 1)
s = s.replace('''<a href="${pageName === 'home' ? '' : base(lang)}#vine-rush-2" translate="no">''', '''<a href="${base(lang)}vine-rush-2/" translate="no"${pageName === 'vine-rush-2' ? ' aria-current="page"' : ''}>''')
s = s.replace('''<a href="${pageName === 'home' ? '' : base(lang)}#vine-rush" translate="no">''', '''<a href="${base(lang)}vine-rush/" translate="no"${pageName === 'vine-rush' ? ' aria-current="page"' : ''}>''')
s = s.replace('<a href="/2/?more">Monkey Vine Rush 2</a>', '<a href="${base(lang)}vine-rush-2/">Monkey Vine Rush 2</a>\n      <a href="${base(lang)}vine-rush/">Monkey Vine Rush</a>')
open('src/build.js', 'w', encoding='utf8', newline='\n').write(s)

# monkeyvinerush.com/2/ stays the quick link to the store; "?more", computers and iPhones (until it is out there) get the full page
g = open('src/get2.html', encoding='utf8').read()
g = g.replace("  if (kind === 'ios' && !inv && !stay)", "  if (!inv && (stay || (kind !== 'ios' && kind !== 'android'))) { const L = ['es','fr','de','pt','it','nl','pl','sv','ru','zh','zh-TW','ja','ko','tr','id']; let l = ''; for (const x of navigator.languages || [navigator.language || 'en']) { const s = x.toLowerCase(), k = /^zh-(tw|hk|mo|hant)/.test(s) ? 'zh-TW' : s.slice(0, 2); if (k === 'en') break; if (L.includes(k)) { l = k + '/'; break; } } location.replace('/' + l + 'vine-rush-2/' + (src !== 'site' ? '?src=' + src : '')); return; }\n  if (kind === 'ios' && !inv && !stay)", 1)
open('src/get2.html', 'w', encoding='utf8', newline='\n').write(g)

c = open('assets/home.css', encoding='utf8').read() + '''
/* each game's own page (2026-12-31) */
.game{text-decoration:none;color:inherit}.top nav a[aria-current="page"]{opacity:1;color:var(--banana)}
.stats.s2{margin-top:-40px;z-index:4}.stats.s2 .wrap{grid-template-columns:repeat(3,1fr);background:#3a1626;border-color:rgba(255,190,120,.25)}
.f2s{padding:80px 0 30px;background:linear-gradient(180deg,#2b1220,#1a0c16)}.f2s .wrap{display:grid;gap:26px}
.f2{position:relative;isolation:isolate;overflow:hidden;border-radius:32px;background:#2b1220 center/cover;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);align-items:center;gap:30px;min-height:520px;padding:0 56px}
.f2::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(32,10,22,.92) 0,rgba(32,10,22,.7) 45%,rgba(32,10,22,.15))}.f2.flip::before{transform:scaleX(-1)}.f2.flip .f2t{order:2}
.f2t h2{font-size:clamp(2.2rem,4.6vw,3.7rem);color:var(--banana)}.f2t p{font-size:1.22rem;color:#fff;margin:14px 0 0;max-width:34ch}
.f2p{align-self:end;justify-self:center;width:min(290px,64vw);margin:44px 0 -70px;padding:10px;border-radius:40px;background:#0e060a;box-shadow:0 40px 70px rgba(0,0,0,.6),0 0 0 2px rgba(255,190,120,.35)}.f2p img{width:100%;height:auto;aspect-ratio:9/16;object-fit:cover;border-radius:31px}
.worlds2{padding:80px 0;background:#1a0c16}.worlds2 h2{font-size:clamp(2.2rem,4.8vw,3.6rem);text-align:center;margin-bottom:36px}
.wgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.wgrid figure{margin:0;border-radius:18px;overflow:hidden}.wgrid img{width:100%;height:auto;aspect-ratio:800/388;object-fit:cover;transition:transform .5s ease}.wgrid figure:hover img{transform:scale(1.05)}
.gstores.c{justify-content:center;margin-top:24px}
.other{padding:20px 0 80px}.other .game{flex-direction:row;align-items:stretch}.other .game-pic{flex:0 0 46%;aspect-ratio:auto}.other .game-in{justify-content:center;padding:34px 40px}.other .game-in span,.other .game-in b.gname{display:block}.other .gmore{text-decoration:underline}
@media (max-width:760px){.f2{grid-template-columns:minmax(0,1fr);padding:34px 24px 0;min-height:0;gap:8px;text-align:center}.f2::before{background:linear-gradient(180deg,rgba(32,10,22,.92),rgba(32,10,22,.35))!important}.f2.flip .f2t{order:0}.f2t p{margin-inline:auto}.f2p{margin-top:24px}.wgrid{grid-template-columns:1fr 1fr;gap:10px}.wgrid figure{border-radius:12px}.other .game{flex-direction:column}.other .game-in{padding:22px}}
'''
open('assets/home.css', 'w', encoding='utf8', newline='\n').write(c)
for p in ['home', 'vine-rush', 'vine-rush-2']:
    x = open(f'src/{p}.html', encoding='utf8').read().replace('home.css?v=6', 'home.css?v=7'); open(f'src/{p}.html', 'w', encoding='utf8', newline='\n').write(x)
