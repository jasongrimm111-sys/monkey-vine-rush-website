# 2026-12-31: the home page puts the two games side by side first, a new Monkey Vine Rush 2 banner, then the first game
import json,io
L='en es fr de pt it nl pl sv ru zh zh-TW ja ko tr id'.split()
T={
'pick_h':['Two games. Which will you play first?','Dos juegos. ¿A cuál jugarás primero?','Deux jeux. Lequel essayer en premier ?','Zwei Spiele. Welches spielst du zuerst?','Dois jogos. Qual você vai jogar primeiro?','Due giochi. Con quale inizi?','Twee games. Welke speel je eerst?','Dwie gry. W którą zagrasz najpierw?','Två spel. Vilket spelar du först?','Две игры. С какой начнёшь?','两款游戏，先玩哪一款？','兩款遊戲，先玩哪一款？','ゲームは2つ。どちらから遊ぶ？','두 가지 게임, 무엇부터 해 볼까요?','İki oyun. Önce hangisini oynayacaksın?','Dua game. Mau main yang mana dulu?'],
'pick_p':['Two very different ways to play. Both are free to download.','Dos formas de jugar muy distintas. Los dos se descargan gratis.','Deux façons de jouer très différentes. Les deux se téléchargent gratuitement.','Zwei ganz verschiedene Arten zu spielen. Beide kannst du kostenlos laden.','Duas formas de jogar bem diferentes. Os dois são grátis para baixar.','Due modi di giocare molto diversi. Entrambi si scaricano gratis.','Twee heel verschillende manieren om te spelen. Allebei gratis te downloaden.','Dwa zupełnie różne sposoby grania. Obie pobierzesz za darmo.','Två helt olika sätt att spela. Båda är gratis att ladda ner.','Два совсем разных способа играть. Обе можно скачать бесплатно.','玩法截然不同，都可以免费下载。','玩法截然不同，都可以免費下載。','遊び方はまったく違います。どちらも無料でダウンロードできます。','플레이 방식이 완전히 다릅니다. 둘 다 무료로 다운로드할 수 있어요.','Birbirinden çok farklı iki oynanış. İkisi de ücretsiz indirilir.','Dua cara bermain yang sangat berbeda. Keduanya gratis diunduh.'],
'g2_how':['Run, jump and slide in 3D','Corre, salta y deslízate en 3D','Cours, saute et glisse en 3D','Renne, springe und rutsche in 3D','Corra, pule e deslize em 3D','Corri, salta e scivola in 3D','Ren, spring en glijd in 3D','Biegaj, skacz i ślizgaj się w 3D','Spring, hoppa och glid i 3D','Беги, прыгай и скользи в 3D','3D 世界里奔跑、跳跃、滑行','3D 世界裡奔跑、跳躍、滑行','3Dの世界を走る、跳ぶ、滑る','3D 세계에서 달리고, 뛰고, 미끄러지기','3D dünyada koş, zıpla, kay','Lari, lompat, dan meluncur dalam 3D'],
'g2_howp':['Swipe to dodge obstacles, grab bananas and throw them at giant bosses.','Desliza el dedo para esquivar obstáculos, coge plátanos y lánzaselos a jefes gigantes.','Glisse le doigt pour esquiver les obstacles, attrape des bananes et lance-les sur des boss géants.','Wische, um Hindernissen auszuweichen, sammle Bananen und wirf sie auf riesige Bosse.','Deslize o dedo para desviar dos obstáculos, pegue bananas e jogue nos chefões gigantes.','Scorri per schivare gli ostacoli, raccogli banane e lanciale contro boss giganti.','Veeg om obstakels te ontwijken, pak bananen en gooi ze naar gigantische bazen.','Przesuwaj palcem, by omijać przeszkody, zbieraj banany i rzucaj nimi w wielkich bossów.','Svep för att undvika hinder, plocka bananer och kasta dem på jättelika bossar.','Проводи по экрану, чтобы уворачиваться, собирай бананы и бросай их в огромных боссов.','滑动躲避障碍，收集香蕉，再把它们扔向巨型首领。','滑動閃避障礙，收集香蕉，再把它們丟向巨型首領。','スワイプで障害物をよけ、バナナを集めて巨大ボスに投げつけよう。','화면을 밀어 장애물을 피하고, 바나나를 모아 거대한 보스에게 던지세요.','Kaydırarak engellerden kaç, muzları topla ve dev patronlara fırlat.','Geser untuk menghindari rintangan, kumpulkan pisang, lalu lemparkan ke bos raksasa.'],
'g1_how':['Hold, swing and let go','Mantén pulsado, balancéate y suelta','Maintiens, balance-toi et lâche','Halten, schwingen, loslassen','Segure, balance e solte','Tieni premuto, dondola e lascia','Vasthouden, slingeren en loslaten','Przytrzymaj, rozbujaj się i puść','Håll in, svinga och släpp','Держи, раскачивайся и отпускай','按住、摆荡、松手','按住、擺盪、放手','長押しして、揺れて、離す','누르고, 흔들고, 놓기','Basılı tut, sallan ve bırak','Tahan, berayun, lalu lepas'],
'g1_howp':['The side-on original. One thumb is all it takes: leap from vine to vine and time every jump.','El original, visto de lado. Basta un pulgar: salta de liana en liana y calcula bien cada salto.','L’original, vu de côté. Un pouce suffit : saute de liane en liane au bon moment.','Das Original in der Seitenansicht. Ein Daumen genügt: Spring von Liane zu Liane, immer im richtigen Moment.','O original, visto de lado. Basta um polegar: pule de cipó em cipó e acerte o tempo de cada salto.','L’originale, visto di lato. Basta un pollice: salta di liana in liana con il tempismo giusto.','Het origineel, van opzij gezien. Eén duim is genoeg: spring van liaan naar liaan en kies het juiste moment.','Oryginał widziany z boku. Wystarczy jeden kciuk: skacz z liany na lianę w idealnym momencie.','Originalet, sett från sidan. En tumme räcker: hoppa från lian till lian och pricka rätt ögonblick.','Первая игра, вид сбоку. Хватит одного пальца: прыгай с лианы на лиану и лови нужный момент.','横版原作，一根拇指就能玩：在藤蔓间飞跃，把握每次起跳的时机。','橫向捲軸原作，一根拇指就能玩：在藤蔓間飛躍，抓準每次起跳的時機。','横から見る初代ゲーム。親指1本でOK。タイミングよくツルからツルへ跳び移ろう。','옆에서 보는 오리지널 게임. 엄지 하나면 충분해요. 타이밍을 맞춰 덩굴에서 덩굴로 뛰어넘으세요.','Yandan görünümlü ilk oyun. Tek başparmak yeter: sarmaşıktan sarmaşığa atla, zamanlamayı tuttur.','Game orisinal dengan tampilan samping. Cukup satu jempol: lompat dari sulur ke sulur di saat yang tepat.'],
'tag_orig':['The original','El original','L’original','Das Original','O original','L’originale','Het origineel','Oryginał','Originalet','Первая игра','原作','原作','初代','오리지널','İlk oyun','Orisinal'],
'see_more':['Find out more','Más información','En savoir plus','Mehr erfahren','Saiba mais','Scopri di più','Meer informatie','Dowiedz się więcej','Läs mer','Подробнее','了解更多','瞭解更多','もっと見る','자세히 보기','Daha fazla bilgi','Selengkapnya'],
'ios_soon2':['Coming soon to iPhone and iPad','Muy pronto en iPhone y iPad','Bientôt sur iPhone et iPad','Bald für iPhone und iPad','Em breve no iPhone e iPad','Presto su iPhone e iPad','Binnenkort op iPhone en iPad','Wkrótce na iPhonie i iPadzie','Kommer snart till iPhone och iPad','Скоро на iPhone и iPad','即将登陆 iPhone 和 iPad','即將登陸 iPhone 和 iPad','iPhoneとiPadにも近日登場','iPhone과 iPad에도 곧 출시','Çok yakında iPhone ve iPad’de','Segera hadir di iPhone dan iPad'],
'g2_big':['24 worlds. Giant bosses. Run!','24 mundos. Jefes gigantes. ¡Corre!','24 mondes. Des boss géants. Cours !','24 Welten. Riesige Bosse. Lauf!','24 mundos. Chefões gigantes. Corra!','24 mondi. Boss giganti. Corri!','24 werelden. Gigantische bazen. Ren!','24 światy. Wielcy bossowie. Biegnij!','24 världar. Jättelika bossar. Spring!','24 мира. Огромные боссы. Беги!','24 个世界，巨型首领，快跑！','24 個世界，巨型首領，快跑！','24の世界。巨大ボス。走れ！','24개의 세계, 거대한 보스. 달려!','24 dünya. Dev patronlar. Koş!','24 dunia. Bos raksasa. Lari!'],
}
for i,l in enumerate(L):
    p=f'src/i18n/{l}.json'; d=json.load(open(p,encoding='utf8'))
    for k,v in T.items(): assert len(v)==16,k; d[k]=v[i]
    open(p,'w',encoding='utf8',newline='\n').write(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
h=open('src/home.html',encoding='utf8').read()
a=h.index('  <section class="hero">'); b=h.index('  <section class="block" id="features">'); old=h[a:b]
g=old.index('  <section class="g2"'); one=old[:g]
one=one.replace('<section class="hero">','<section class="hero one" id="vine-rush" aria-labelledby="oneh">',1).replace('<p class="eyebrow">{{hero_eyebrow}}</p>','<p class="eyebrow">{{tag_orig}} · {{hero_eyebrow}}</p>',1).replace('<h1 class="title">','<h2 class="title" id="oneh">',1)
i=one.index('<h2 class="title"'); j=one.index('</h1>',i); one=one[:j]+'</h2>'+one[j+5:]
new='''  <section class="pick" id="games" aria-labelledby="pickh">
    <div class="wrap">
      <h1 id="pickh">{{pick_h}}</h1>
      <p class="pick-p">{{pick_p}}</p>
      <div class="pick-two">
        <article class="game two">
          <a class="game-pic" href="#vine-rush-2" tabindex="-1" aria-hidden="true"><img src="/img/pick2.webp?v=1" alt="" width="1200" height="750" fetchpriority="high"></a>
          <div class="game-in">
            <span class="tag">{{g2tag}}</span>
            <h2 class="gname" translate="no">Monkey <b>Vine Rush</b> <i>2</i></h2>
            <p class="ghow">{{g2_how}}</p>
            <p class="gp">{{g2_howp}}</p>
            <div class="gstores">{{stores2}}</div>
            <a class="gmore" href="#vine-rush-2">{{see_more}}<span class="sr"> Monkey Vine Rush 2</span></a>
          </div>
        </article>
        <article class="game first">
          <a class="game-pic" href="#vine-rush" tabindex="-1" aria-hidden="true"><img src="/img/pick1.webp?v=1" alt="" width="1200" height="750"></a>
          <div class="game-in">
            <span class="tag m">{{tag_orig}}</span>
            <h2 class="gname" translate="no">Monkey <b>Vine Rush</b></h2>
            <p class="ghow">{{g1_how}}</p>
            <p class="gp">{{g1_howp}}</p>
            <div class="gstores"><a class="badge-link" href="https://apps.apple.com/app/id6825472830"><img src="/img/app-store-badge.svg" alt="{{badge_alt}}" width="156" height="52"></a>{{googlePlay}}</div>
            <a class="gmore" href="#vine-rush">{{see_more}}<span class="sr"> Monkey Vine Rush</span></a>
          </div>
        </article>
      </div>
    </div>
  </section>

  <section class="g2" id="vine-rush-2" aria-labelledby="g2h">
    <div class="g2-in wrap">
      <div class="g2txt reveal">
        <span class="tag">{{g2tag}}</span>
        <p class="gname big" translate="no">Monkey <b>Vine Rush</b> <i>2</i></p>
        <h2 id="g2h">{{g2_big}}</h2>
        <p>{{g2_p}}</p>
        <div class="gstores">{{stores2}}</div>
        <a class="gmore" href="/2/?more">{{see_more}}<span class="sr"> Monkey Vine Rush 2</span></a>
      </div>
      <div class="g2film reveal">{{trailer2}}</div>
    </div>
    <div class="g2cast" aria-hidden="true"><img src="/img/g2-knight.webp" alt="" loading="lazy"><img src="/img/g2-chip.webp" alt="" loading="lazy"><img src="/img/g2-dragon.webp" alt="" loading="lazy"></div>
  </section>

'''
h=h[:a]+new+one+h[b:]
h=h.replace('home.css?v=2','home.css?v=3').replace('<link rel="preload" as="image" href="/img/teaser-poster.webp?v=6">','<link rel="preload" as="image" href="/img/pick2.webp?v=1">')
open('src/home.html','w',encoding='utf8',newline='\n').write(h)
s=open('src/build.js',encoding='utf8').read()
s=s.replace("      g2tag: t(","""      // Monkey Vine Rush 2's own store buttons: only the stores it is out in (src/game2.json)
      stores2: (G2.apple ? `<a class="badge-link" href="https://apps.apple.com/app/id${G2.appleId}"><img src="/img/app-store-badge.svg" alt="Monkey Vine Rush 2: ${t('badge_alt')}" width="156" height="52"></a>` : '') + (G2.android ? `<a class="badge-link" href="https://play.google.com/store/apps/details?id=${G2.playId}"><img src="/img/google-play-badge.png" alt="Monkey Vine Rush 2: ${t('badge_play_alt')}" width="175" height="52"></a>` : '') + (G2.apple ? '' : `<span class="ios-soon">${t('ios_soon2')}</span>`),
      g2tag: t(""",1)
x=s.index("""      <a href="${pageName === 'home' ? '' : base(lang)}#features">"""); y=s.index('\n',x)
s=s[:x]+"""      <a href="${pageName === 'home' ? '' : base(lang)}#vine-rush-2" translate="no">Vine Rush 2</a>
      <a href="${pageName === 'home' ? '' : base(lang)}#vine-rush" translate="no">Vine Rush</a>"""+s[y:]
# the store buttons in the top bar only ever meant the first game: the games' own buttons are in their panels now
x=s.index('    <a class="badge-link sm hdr-badge" href='); y=s.index('    <button class="menu-btn"',x); s=s[:x]+"""    <a class="getbtn" href="${pageName === 'home' ? '' : base(lang)}#games">${t('get_games')}</a>\n"""+s[y:]
s=s.replace('<a href="/2/?more">Monkey Vine Rush 2</a>\n      <button type="button" class="cklink"','<a href="/2/?more">Monkey Vine Rush 2</a>\n      <button type="button" class="cklink"')
open('src/build.js','w',encoding='utf8',newline='\n').write(s)
G=['Get the games','Consigue los juegos','Obtenir les jeux','Spiele laden','Baixar os jogos','Scarica i giochi','Download de games','Pobierz gry','Hämta spelen','Скачать игры','下载游戏','下載遊戲','ゲームを入手','게임 받기','Oyunları indir','Unduh game']
for i,l in enumerate(L):
    p=f'src/i18n/{l}.json'; d=json.load(open(p,encoding='utf8')); d['get_games']=G[i]; open(p,'w',encoding='utf8',newline='\n').write(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
c=open('assets/home.css',encoding='utf8').read(); k=c.index('/* Monkey Vine Rush 2 */'); c=c[:k].rstrip()+'''

/* the two games side by side (2026-12-31): game 2 is warm (sunset), the first game is green, everywhere on the page */
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.getbtn{flex:none;text-decoration:none;font-weight:700;background:var(--banana);color:#3a2210;border-radius:999px;padding:10px 20px;white-space:nowrap;transition:transform .18s ease}.getbtn:hover{transform:translateY(-2px)}
.pick{padding:112px 0 72px;background:radial-gradient(1000px 520px at 22% 0%,rgba(255,138,60,.22),transparent 65%),radial-gradient(1000px 520px at 80% 0%,rgba(60,220,170,.24),transparent 65%),var(--leaf-950)}
.pick h1{font-size:clamp(2.1rem,4.6vw,3.7rem);text-align:center;color:#fff;text-wrap:balance}
.pick-p{text-align:center;color:#d6eadc;font-size:1.15rem;margin:14px auto 36px;max-width:60ch}
.pick-two{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.game{display:flex;flex-direction:column;border-radius:28px;overflow:hidden;background:var(--leaf-900);box-shadow:0 30px 60px rgba(0,0,0,.4)}
.game.two{background:linear-gradient(180deg,#5a1f2b,#321326)}.game.first{background:linear-gradient(180deg,#14604a,#0c3527)}
.game-pic{display:block;overflow:hidden;aspect-ratio:16/9}.game-pic img{width:100%;height:100%;object-fit:cover;transition:transform .5s ease}.game:hover .game-pic img{transform:scale(1.04)}
.game-in{flex:1;display:flex;flex-direction:column;align-items:flex-start;padding:24px 28px 26px}
.game .tag{margin-bottom:10px}.tag.m{background:rgba(164,255,180,.12);color:var(--mint);border-color:rgba(164,255,180,.4)}
.gname{font-family:'Lilita One',sans-serif!important;font-weight:400!important;font-size:clamp(1.9rem,3.2vw,2.6rem);line-height:1;color:#fff;margin:0}.gname b{font-weight:400;color:var(--banana)}.gname i{font-style:normal}
.ghow{margin:14px 0 0;font-weight:700;font-size:1.25rem;line-height:1.25;color:#fff}.gp{margin:6px 0 20px;color:#dfe9e2}
.gstores{display:flex;flex-wrap:wrap;align-items:center;gap:12px 14px;margin-top:auto}.gstores .badge-link img{height:52px}
.ios-soon{font-weight:600;font-size:.98rem;color:#ffe3c4}
.gmore{display:inline-block;margin-top:14px;padding:8px 0;font-weight:700;color:var(--banana);text-underline-offset:4px}
.g2,.hero.one{scroll-margin-top:0}
.g2{position:relative;isolation:isolate;overflow:hidden;background:#2b1220 url(/img/g2-bg.webp?v=1) center 40%/cover no-repeat}
.g2::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(38,12,28,.9) 0%,rgba(38,12,28,.66) 38%,rgba(38,12,28,.1) 70%),linear-gradient(180deg,var(--leaf-950) 0,transparent 110px)}
.g2-in{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,320px);gap:40px;align-items:center;min-height:min(900px,100svh);padding:110px 0 70px;position:relative;z-index:2}
.g2txt{max-width:560px;padding-bottom:210px}
.gname.big{font-size:clamp(3rem,6.4vw,5.6rem);line-height:.95;text-shadow:0 5px 0 rgba(40,8,20,.6),0 16px 36px rgba(0,0,0,.4)}.gname.big b{white-space:nowrap}
.g2txt h2{font-size:clamp(1.5rem,2.7vw,2.1rem);line-height:1.12;margin:18px 0 8px;color:#ffd9a8}.g2txt p:not(.gname){color:#fbeee6;font-size:1.12rem;margin:0 0 22px;text-shadow:0 1px 10px rgba(30,5,15,.7)}
.g2film .tr2{box-shadow:0 0 0 7px #17090f,0 0 0 9px rgba(255,190,120,.5),0 40px 80px rgba(0,0,0,.6)}
.g2cast{position:absolute;z-index:1;left:max(20px,calc(50% - 590px));bottom:-14px;display:flex;align-items:flex-end;pointer-events:none}
.g2cast img{width:auto;height:clamp(180px,17vw,230px);filter:drop-shadow(0 14px 18px rgba(20,4,10,.6))}.g2cast img+img{margin-left:-6px}
.hero.one{min-height:0;padding:96px 0 110px}.hero.one h2.title{font-family:'Lilita One',sans-serif!important;font-weight:400!important;font-size:clamp(3.6rem,7.4vw,6.8rem);line-height:.93;color:#fff;text-shadow:0 6px 0 rgba(6,40,24,.55),0 18px 40px rgba(0,0,0,.3)}.hero.one h2 .nw{white-space:nowrap}.hero.one h2 .fly{display:block;color:var(--banana)}
@media (max-width:900px){.hero.one h2{order:2;text-align:center}.g2-in{grid-template-columns:minmax(0,1fr);gap:30px;padding:72px 0 230px;min-height:0}.g2::before{background:linear-gradient(180deg,var(--leaf-950) 0,rgba(38,12,28,.82) 90px,rgba(38,12,28,.72) 70%,rgba(38,12,28,.15) 100%)}.g2txt{padding:0;max-width:none;text-align:center}.g2txt .gstores{justify-content:center}.g2cast{left:0;right:0;justify-content:center}.g2cast img{height:min(210px,46vw)}}
@media (max-width:760px){.pick{padding:92px 0 48px}.pick-two{grid-template-columns:minmax(0,1fr);gap:20px}.pick-p{margin-bottom:24px}.game-in{padding:20px 20px 20px}.getbtn{margin-left:auto;padding:9px 16px;font-size:.95rem}}
@media (prefers-reduced-motion:reduce){.game-pic img,.getbtn{transition:none}}
'''
open('assets/home.css','w',encoding='utf8',newline='\n').write(c)
