// 総合テスト（指示書の9項目）
// 使い方: python3 -m http.server 8765 を別に起動して
//   KURI_PW='パスワード' node tools/test_all.js
// （パスワードはファイルに書かないこと）
const {chromium,devices}=require('playwright');const fs=require('fs');
const D=(process.env.OUT||require('os').tmpdir())+'/';const PW=process.env.KURI_PW;if(!PW){console.error('KURI_PW にパスワードを入れて実行してください');process.exit(2)}const K='kurimanju-care-v1';
const URL_=process.env.URL||'http://localhost:8765/';
const R=[];const ok=(cat,name,pass,detail='')=>{R.push({cat,name,pass,detail});console.log((pass?'○':'×')+' ['+cat+'] '+name+(detail?' … '+detail:''))};
const errs=[];
const JST=s=>new Date(s+'+09:00');
async function boot(b,{time,seed,vp={width:390,height:844},dev,ctx}={}){
  const c=ctx||await b.newContext({...(dev||{viewport:vp}),timezoneId:'Asia/Tokyo',serviceWorkers:'block',acceptDownloads:true});
  const p=await c.newPage();p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console:'+m.text())});
  if(time)await p.clock.install({time});
  if(seed)await p.addInitScript(([k,s])=>{if(!sessionStorage.getItem('__seeded')){localStorage.setItem(k,JSON.stringify(s));sessionStorage.setItem('__seeded','1')}},[K,seed]);
  await p.goto(URL_);
  if(await p.$('#pw')&&await p.isVisible('#pw')){await p.fill('#pw',PW);await p.click('#go')}
  await p.waitForSelector('#spr',{timeout:20000});await p.waitForTimeout(600);return {c,p}}
const getS=p=>p.evaluate(k=>JSON.parse(localStorage.getItem(k)),K);
const adv=async(p,ms)=>{await p.clock.runFor(ms)};
const T0=JST('2026-12-13T13:00:00').getTime();
const base=()=>({v:1,born:T0-3*864e5,last:T0,h:50,m:50,c:50,e:70,t:30,sl:20,sat:50,b:30,cans:3,sleep:false,dk:[],log:[{at:T0-6e5,s:'テスト開始'}]});

(async()=>{const b=await chromium.launch();
// ===== 1・2 お世話ボタンとステータス =====
{const {c,p}=await boot(b,{time:T0,seed:base()});
 const step=async(a,x,wait=2000)=>{const s0=await getS(p);await p.click(`button[data-a="${a}"]`);if(a==='walk')await p.click('button[data-wl]');if(x)await p.click(`button[data-x="${x}"]`);await adv(p,wait);const s1=await getS(p);const lg=await p.$$eval('#log li',l=>l.map(e=>e.textContent)[0]||'');const bub=await p.textContent('#bub').catch(()=>'');return {s0,s1,lg,bub}};
 const d=(r,k)=>Math.round(r.s1[k]-r.s0[k]);
 let r=await step('snack','kaki');ok('お世話','おつまみ（かきのたね）',d(r,'h')>0,'おなか '+r.s0.h.toFixed(0)+'→'+r.s1.h.toFixed(0));
 r=await step('oyatsu','dango');ok('お世話','おやつ（だんご）',d(r,'h')>0||d(r,'m')>0,'おなか'+(d(r,'h')>=0?'+':'')+d(r,'h')+' ごきげん'+(d(r,'m')>=0?'+':'')+d(r,'m'));
 r=await step('drink','beer',3000);ok('お世話','おさけ（ビール）',d(r,'t')>0,'ほろよい '+r.s0.t.toFixed(0)+'→'+r.s1.t.toFixed(0));
 r=await step('water');ok('お世話','おみず',d(r,'t')<0,'ほろよい '+r.s0.t.toFixed(0)+'→'+r.s1.t.toFixed(0));
 r=await step('relax',null,7000);ok('お世話','のんびり',d(r,'m')>0,'ごきげん+'+d(r,'m'));
 r=await step('play',null,4000);ok('お世話','あそぶ',(d(r,'m')>0||Math.round(r.s0.m)>=99)&&d(r,'e')<0,'ごきげん '+r.s0.m.toFixed(0)+'→'+r.s1.m.toFixed(0)+' げんき'+d(r,'e'));
 r=await step('walk',null,8000);ok('お世話','おさんぽ',d(r,'e')<0&&/おさんぽ/.test(JSON.stringify(r.s1.log)),'げんき'+d(r,'e')+' 「'+(r.s1.log.map(x=>x.s).find(x=>/おさんぽ/.test(x))||'')+'」');
 {await p.click('button[data-a="walk"]');const wl=await p.textContent('button[data-wl]');await p.click('button[data-wl]');await adv(p,1500);const s2=await getS(p);ok('おさんぽ','おさんぽは 1時間に 1回（2回目は まだ）',/あと 60分/.test(wl)&&s2.log.filter(x=>/^おさんぽ：/.test(x.s)).length===1&&!!s2.walkAt,(wl||'').replace(/\s+/g,' ')+' / おさんぽ '+s2.log.filter(x=>/^おさんぽ：/.test(x.s)).length+'回');menu='';if(await p.isVisible('button[data-back]'))await p.click('button[data-back]')}
 r=await step('talk',null,1500);const tkOpen=await p.isVisible('#talk');await p.fill('#tki','つかれた');await p.press('#tki','Enter');await adv(p,1500);const tkRep=await p.evaluate(()=>[...document.querySelectorAll('#tkl .k')].pop()?.textContent||'');await p.click('#tkx');ok('お世話','はなしかける（会話）',tkOpen&&tkRep.length>3,'「つかれた」→「'+tkRep+'」');
 await p.click('#perb0');await adv(p,300);const perOpen=await p.isVisible('#per');await p.click('#pMain');await adv(p,1500);const ps1=await getS(p);const pb=await p.textContent('#perb0');await p.click('#perb0');await adv(p,300);await p.click('#pMain');await adv(p,1500);const ps2=await getS(p);if(await p.isVisible('#per'))await p.click('#perx');
 ok('せいり','せいり手帳で はじまった／おわった',perOpen&&!!ps1.pon&&/1日目/.test(pb)&&!ps2.pon&&Object.keys(ps2.pd).length>=1,'ボタン「'+pb.trim()+'」→ おわったあと 記録'+Object.keys(ps2.pd).length+'日');
 {const s0=await getS(p);await p.click('#rqb');await adv(p,300);const vis=await p.isVisible('#rq');const n=await p.$$eval('.rql li',l=>l.length);await p.click('#rqx');ok('おねがい','きょうの おねがい3つ・スタンプカード',vis&&n===3&&s0.rq&&s0.rq.l.length===3,s0.rq.l.map(x=>x.t+(x.c>=x.n?'✓':'')).join('／'))}
 r=await step('pet',null,2500);ok('お世話','なでる',d(r,'m')>0||Math.round(r.s0.m)>=99,'ごきげん '+r.s0.m.toFixed(0)+'→'+r.s1.m.toFixed(0)+(Math.round(r.s0.m)>=99?'（もう満タン）':''));
 r=await (async()=>{const s0=await getS(p);await p.click('button[data-a="clean"]');await p.click('button[data-sw]');await adv(p,2500);return {s0,s1:await getS(p)}})();ok('お世話','おかたづけ',r.s1.cans===0&&d(r,'c')>0,'空き缶 '+r.s0.cans+'→'+r.s1.cans);
 r=await (async()=>{const s0=await getS(p);await p.click('button[data-a="bath"]');await p.click('button[data-bt]');await adv(p,3500);return {s0,s1:await getS(p)}})();ok('お世話','おふろ',Math.round(r.s1.c)===100,'きれいさ '+r.s0.c.toFixed(0)+'→'+r.s1.c.toFixed(0));
 r=await step('sleep',null,2000);const sl0=r.s1;const dis=await p.$eval('button[data-a="play"]',e=>e.disabled);ok('お世話','ねかせる',r.s1.sleep===true&&dis,'ねている間は他のボタンが押せない');
 await adv(p,60*6e4);const sMid=await getS(p);
 r=await step('sleep',null,2000);ok('お世話','おこす',r.s1.sleep===false,'');
 ok('ステータス','ねている間に げんきが回復',sMid.e>sl0.e+10,'げんき '+sl0.e.toFixed(0)+'→'+sMid.e.toFixed(0)+'（1時間）');
 // 時間で減る
 const a0=await getS(p);await adv(p,2*3600e3);const a1=await getS(p);
 ok('ステータス','時間がたつと おなかが減る',a1.h<a0.h,'2時間で おなか '+a0.h.toFixed(0)+'→'+a1.h.toFixed(0));
 ok('ステータス','数値が0〜100の範囲',['h','m','c','e','t','sl','sat'].every(k=>a1[k]>=0&&a1[k]<=100));
 // 二重タップ
 const chuN=s=>(s.uts||[]).filter(k=>k==='chu').length;const z0=chuN(await getS(p));await p.click('button[data-a="drink"]');await p.click('button[data-x="chu"]');await p.click('button[data-a="drink"]').catch(()=>{});await p.click('button[data-x="chu"]').catch(()=>{});await adv(p,500);
 ok('お世話','連打しても1回だけ',chuN(await getS(p))-z0===1,'缶 +'+(chuN(await getS(p))-z0));
 if(await p.isVisible('button[data-back]'))await p.click('button[data-back]');
 // 組み合わせ
 await adv(p,5*6e4);await p.click('button[data-a="drink"]');await p.click('button[data-x="beer"]');await adv(p,3500);await p.click('button[data-a="snack"]');await p.click('button[data-x="sau"]');await adv(p,4000);
 const pr=await getS(p);ok('お世話','食べ物と飲み物の組み合わせ',!!(pr.pairs&&pr.pairs['beer+sau']),'ビール＋ソーセージ');
 await p.screenshot({path:D+'p7_care.png'});await c.close()}

// ===== 3 キャラクターが自然に動く（さわらずに20分） =====
{const {c,p}=await boot(b,{time:JST('2026-12-13T18:10:00').getTime(),seed:{...base(),born:T0-10*864e5,b:80,t:0,last:JST('2026-12-13T18:10:00').getTime()}});
 const sp=new Set(),moods=new Set(),bubs=new Set();let stroll=0;
 const l0=(await getS(p)).log.length;
 for(let i=0;i<240;i++){await adv(p,5000);const v=await p.evaluate(()=>({s:document.querySelector('#spr').getAttribute('href'),m:document.querySelector('#mood').textContent,b:document.querySelector('#bub').textContent,st:document.querySelector('#kuri').classList.contains('stroll')}));sp.add(v.s);moods.add(v.m);if(v.b)bubs.add(v.b.trim());if(v.st)stroll++}
 const s=await getS(p);const auto=s.log.slice(l0-s.log.length||0);
 const spNames=await p.evaluate(a=>{const r={};for(const[k,v] of Object.entries(window.__S||{}))r[v]=k;return a.map(x=>r[x]||'?')},[...sp]);
 ok('自然な動き','さわらなくても表情が変わる',sp.size>=4,sp.size+'種類（'+spNames.join('・')+'）');
 ok('自然な動き','自分で行動する（画面の説明が変わる）',moods.size>=5,moods.size+'種類：'+[...moods].slice(0,8).join('／'));
 ok('自然な動き','ひとりごと',bubs.size>=2,[...bubs].slice(0,8).join(' '));
 ok('自然な動き','日記に自分の行動が残る',auto.length>=1,auto.map(x=>x.s).slice(0,5).join('／'));
 await c.close()}

// ===== 4 時間帯で背景 =====
for(const [hh,exp] of [['07:00','morning'],['12:00','day'],['17:30','evening'],['22:00','night']]){
 const t=JST('2026-12-13T'+hh+':00').getTime();const {c,p}=await boot(b,{time:t,seed:{...base(),last:t}});
 const bg=await p.getAttribute('#bg','href');const name=await p.evaluate(h=>Object.entries(window.__A||{}).find(([k,v])=>v===h)?.[0]||h,bg);
 ok('背景','時間帯 '+hh,name.includes(exp+'-winter'),name);if(hh==='17:30'||hh==='22:00'||hh==='07:00')await p.screenshot({path:D+'p7_bg_'+exp+'.png',clip:{x:0,y:0,width:390,height:380}});await c.close()}
for(const [md,exp] of [['04-10','spring'],['07-20','summer'],['10-15','autumn'],['01-15','winter']]){
 const t=JST('2027-'+md+'T12:00:00').getTime();const {c,p}=await boot(b,{time:t,seed:{...base(),last:t-3600e3}});
 const bg=await p.getAttribute('#bg','href');const name=await p.evaluate(h=>Object.entries(window.__A||{}).find(([k,v])=>v===h)?.[0]||h,bg);
 ok('背景','季節 '+md,name.includes('day-'+exp),name);await c.close()}
{// 夜の間に時間が進むと背景も変わる
 const t=JST('2026-12-13T18:58:00').getTime();const {c,p}=await boot(b,{time:t,seed:{...base(),last:t}});
 const a=await p.getAttribute('#bg','href');await adv(p,4*6e4);await adv(p,20000);const z=await p.getAttribute('#bg','href');
 ok('背景','開いたまま 夕方→夜 に切りかわる',a!==z);await c.close()}

// ===== おでかけ（おさんぽで見つかる場所） =====
{const t=JST('2026-12-13T14:00:00').getTime();const {c,p}=await boot(b,{time:t,seed:{...base(),wk:2,e:90,h:60,last:t}});
 await p.click('button[data-a="walk"]');await p.click('button[data-wl]');await adv(p,7500);let s=await getS(p);
 ok('おでかけ','おさんぽ3回で 川べりを見つける',s.wk===3&&s.spots.includes('river')&&await p.isVisible('#tip'),'おさんぽ '+s.wk+'回 / '+s.spots.join(',')+' / '+(await p.textContent('#tip')).slice(0,30));
 await p.click('#spb');await p.waitForTimeout(200);const li=await p.$$eval('.spl li',l=>l.map(x=>x.textContent));
 ok('おでかけ','ばしょシート（まだの場所は あと何回）',li.length===8&&/あと 5回/.test(li[2]),li.map(x=>x.slice(0,14)).join(' | '));
 await p.click('button[data-go="river"]');await adv(p,2500);s=await getS(p);const bg=await p.getAttribute('#bg','href');const name=await p.evaluate(h=>Object.entries(window.__A||{}).find(([k,v])=>v===h)?.[0]||h,bg);
 ok('おでかけ','川べりへ移動して 背景が変わる',s.spot==='river'&&name.includes('river-day-winter')&&/川べり/.test(await p.textContent('#spb')),name);
 await adv(p,3000);await p.screenshot({path:D+'p7_spot_river.png',clip:{x:0,y:0,width:390,height:380}});
 const st=await p.evaluate(()=>{const s=JSON.parse(localStorage.getItem('kurimanju-care-v1'));s.wk=60;s.last=Date.now();localStorage.setItem('kurimanju-care-v1',JSON.stringify(s))});
 await p.reload();await p.waitForSelector('#spr');await p.waitForTimeout(600);await adv(p,3500);s=await getS(p);
 ok('おでかけ','おさんぽを続けると 8か所ぜんぶ見つかる（山小屋・海べ・温泉も）',s.spots.length===8&&s.spots.includes('onsen')&&s.spots.includes('koya')&&s.spots.includes('umibe')&&s.spot==='river'&&!!s.dex.mem.allspots,s.spots.join(','));
 {// 山小屋（室内）では 雲や雪を出さない
  await p.evaluate(()=>{const s=JSON.parse(localStorage.getItem('kurimanju-care-v1'));s.spot='koya';s.last=Date.now();localStorage.setItem('kurimanju-care-v1',JSON.stringify(s))});
  await p.reload();await p.waitForSelector('#spr');await p.waitForTimeout(600);await adv(p,2000);const bg=await p.getAttribute('#bg','href');const name=await p.evaluate(h=>Object.entries(window.__A||{}).find(([k,v])=>v===h)?.[0]||h,bg);
  const v=await p.evaluate(()=>({cl:document.querySelector('#clouds').getAttribute('opacity'),fall:document.querySelector('#fall').children.length}));
  ok('おでかけ','山小屋は へやの中の背景（雲・雪なし）',name.includes('koya-')&&v.cl==='0'&&v.fall===0,name+' 雲'+v.cl+' ふるもの'+v.fall);await p.screenshot({path:D+'p7_spot_koya.png',clip:{x:0,y:0,width:390,height:380}})}
 await c.close()}

// ===== ミニゲーム「おせなか ながし」 =====
{const t=JST('2026-12-13T16:00:00').getTime();const {c,p}=await boot(b,{time:t,seed:{...base(),c:30,last:t}});
 await p.click('button[data-a="bath"]');await p.click('button[data-ws]');await p.waitForTimeout(200);
 const r=await p.locator('#wsc').boundingBox();const L=(x,y)=>[r.x+x/280*r.width,r.y+y/250*r.height];const ws0=await p.evaluate(()=>__ws());
 await p.evaluate(()=>{window.__wsCalm=1});const t0=Date.now();
 await p.mouse.move(...L(40,80));await p.mouse.down();for(let y=80;y<=240;y+=24){if(y===152){await p.mouse.move(...L(ws0.itch.x,ws0.itch.y),{steps:6});await p.mouse.move(...L(ws0.itch.x+6,ws0.itch.y+4),{steps:3})}for(let k=0;k<2;k++){await p.mouse.move(...L(250,y),{steps:12});await p.waitForTimeout(60);await p.mouse.move(...L(40,y+6),{steps:12});await p.waitForTimeout(60)}}await p.mouse.up();
 const w=await p.evaluate(()=>__ws());ok('せなかながし','行ったり来たり こすると あわ もこもこ・かゆいところ',w.cov>=.7&&w.found===1&&w.left<20&&w.left>0,'あわ '+Math.round(w.cov*100)+'% / かゆいところ '+(w.found?'みつけた':'まだ')+' / つよすぎ '+w.rough+' / のこり '+w.left.toFixed(1)+'びょう');
await p.click('#wsgo');await p.waitForTimeout(1700);const tx=(await p.textContent('#wsbd')).replace(/\s+/g,' ');ok('せなかながし','ザバーで ながして 結果',/ごくらく|きもちいい|さっぱり/.test(tx),tx.slice(0,30));
 await p.click('#wsok');await adv(p,4000);const s=await getS(p);ok('せなかながし','そのまま おふろに はいる・きろく',s.c>=99&&s.ws.n===1&&/せなかを ながしてから/.test(s.log.map(x=>x.s).join()),'きれい '+Math.round(s.c)+' '+JSON.stringify(s.ws));
 await c.close()}

{// せなかながし：じゃま（ふりむく・もぞもぞ）と 時間切れ
 const t=JST('2026-12-13T16:00:00').getTime();const {c,p}=await boot(b,{time:t,seed:{...base(),last:t}});
 await p.click('button[data-a="bath"]');await p.click('button[data-ws]');let turn=0,mv=0;
 for(let i=0;i<60&&!turn;i++){await p.waitForTimeout(200);const w=await p.evaluate(()=>__ws());turn=w.turn;if(!mv)mv=await p.evaluate(()=>!!document.querySelector('#bwm').style.transform)}
 const img=await p.evaluate(()=>document.querySelector('#wsi').getAttribute('src')===__S.side);ok('せなかながし','ときどき ふりむく・うごく（じゃま）',turn===1&&img&&mv,'ふりむき '+turn+' / よこむき絵 '+img+' / うごいた '+mv);
 const r=await p.locator('#wsc').boundingBox();await p.mouse.move(r.x+r.width/2,r.y+r.height/2);await p.mouse.down();await p.mouse.move(r.x+r.width/2+30,r.y+r.height/2,{steps:4});await p.mouse.up();const w3=await p.evaluate(()=>__ws());
 ok('せなかながし','ふりむいている間に こすると くすぐったい',w3.rough>=1,'いやがった '+w3.rough);
 await p.waitForTimeout(1600);await p.evaluate(()=>{window.__wsCalm=1});await p.mouse.move(r.x+r.width*.3,r.y+r.height*.5);await p.mouse.down();for(let k=0;k<3;k++){await p.mouse.move(r.x+r.width*.7,r.y+r.height*.5,{steps:10});await p.waitForTimeout(50);await p.mouse.move(r.x+r.width*.3,r.y+r.height*.55,{steps:10});await p.waitForTimeout(50)}await p.mouse.up();
 const wa=await p.evaluate(()=>__ws());await p.waitForTimeout(5200);const wb=await p.evaluate(()=>__ws());ok('せなかながし','こすらないと あわが きえる（100%は むずかしい）',wa.cov>.04&&wb.cov<wa.cov/2,'あわ '+Math.round(wa.cov*100)+'% → 5秒後 '+Math.round(wb.cov*100)+'%');
 const w4=await p.evaluate(()=>__ws());await p.waitForTimeout(Math.max(0,w4.left*1000)+2200);const tx=(await p.textContent('#wsbd')).replace(/\s+/g,' ');ok('せなかながし','20びょうで 時間切れ → ながして 結果',/じかんぎれ/.test(tx)&&await p.isVisible('#wsok'),tx.slice(0,40));
 await c.close()}

{// おさんぽ 1時間に1回（前のおさんぽから 61分 / 10分）
 for(const [ago,can] of [[61,1],[10,0]]){const t=JST('2026-12-13T14:00:00').getTime();const {c,p}=await boot(b,{time:t,seed:{...base(),e:90,walkAt:t-ago*6e4,last:t}});
  await p.click('button[data-a="walk"]');const wl=(await p.textContent('button[data-wl]')).replace(/\s+/g,' ');await p.click('button[data-wl]');await adv(p,7500);const s=await getS(p);const n=s.log.filter(x=>/^おさんぽ：/.test(x.s)).length;
  ok('おさんぽ',ago+'分前に おさんぽ → '+(can?'また いける':'まだ いけない（あと50分）'),can?n===1:(n===0&&/あと 50分/.test(wl)),wl+' / おさんぽ '+n+'回');await c.close()}}

// ===== ひかえの お知らせ =====
for(const [nm,o,exp] of [['はじめて2日目',{bkA0:-2*864e5},1],['はじめて半日',{bkA0:-.5*864e5},0],['ひかえ3日前',{bkA0:-30*864e5,bkAt:-3*864e5},0],['ひかえ8日前',{bkA0:-30*864e5,bkAt:-8*864e5},1]]){
 const t=JST('2026-12-13T14:00:00').getTime(),sd={...base(),last:t};for(const k in o)sd[k]=t+o[k];const {c,p}=await boot(b,{time:t,seed:sd});await adv(p,6000);const v=await p.isVisible('#bkr');
 if(!exp||!v){ok('ひかえ',nm+' → お知らせ'+(exp?'が出る':'は出ない'),v===!!exp,'お知らせ '+(v?'あり':'なし'));await c.close();continue}
 if(nm==='ひかえ8日前'){await p.click('#bkrl');const s=await getS(p);ok('ひかえ',nm+' → お知らせ・あとでで あした',!await p.isVisible('#bkr')&&s.bkSn-t>=864e5*.99,'つぎ '+Math.round((s.bkSn-t)/36e5)+'時間後');await c.close();continue}
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#bkrd')]);const d=JSON.parse(require('fs').readFileSync(await dl.path(),'utf8'));await p.waitForTimeout(300);const s=await getS(p);
 ok('ひかえ',nm+' → お知らせ・この スマホに 保存',d.v===1&&Array.isArray(d.log)&&!!s.bkAt&&/保存したよ/.test(await p.textContent('#bkrbd')),dl.suggestedFilename());await p.click('#bkrok');
 await p.reload();await p.waitForSelector('#spr');await adv(p,6000);ok('ひかえ','保存したあとは 7日間 出ない',!await p.isVisible('#bkr'),'');await c.close()}

// ===== みちくさ さんぽ（おさんぽゲーム） =====
{const t=JST('2026-12-13T14:00:00').getTime();const {c,p}=await boot(b,{time:t,seed:{...base(),e:90,wk:5,spots:['home','river','flower'],last:t}});
 await p.click('button[data-a="walk"]');await p.click('button[data-sg]');await adv(p,300);const rec=await p.textContent('#sgbd');await p.click('#sgst');let g=await p.evaluate(()=>__sg());
 ok('みちくさ','おさんぽメニューから はじまる（30びょう・ハート3つ）',/おさんぽ1回/.test(rec)&&g.st==='run'&&g.hearts===3&&g.left>29,'のこり '+g.left.toFixed(1)+' / ハート '+g.hearts);
 let jumps=0,maxh=0;const t0=Date.now();while(Date.now()-t0<9000){g=await p.evaluate(()=>__sg());if(!g||g.st!=='run')break;maxh=Math.max(maxh,g.h);if((g.objs.some(o=>o.ob&&o.x>96&&o.x<128)||g.objs.some(o=>!o.ob&&o.h>30&&o.x>80&&o.x<112))&&g.h<1){jumps++;await p.evaluate(()=>document.querySelector('#sgw').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true})))}await p.waitForTimeout(25)}
 g=await p.evaluate(()=>__sg());ok('みちくさ','タップで ジャンプ・おみやげを ひろう',jumps>0&&maxh>60&&g.n>=1,'ジャンプ '+jumps+'回 / たかさ '+Math.round(maxh)+' / おみやげ '+g.n+'こ / ハート '+g.hearts);await p.screenshot({path:D+'p7_sanpo.png'});
 await p.evaluate(()=>{window.__sgGod=1});await p.waitForTimeout(Math.max(0,g.left*1000)+1500);const tx=(await p.textContent('#sgbd')).replace(/\s+/g,' ');
 ok('みちくさ','30びょうで おわって けっか',/おみやげ \d+こ/.test(tx)&&/おさんぽ 1回に かぞえた/.test(tx),tx.slice(0,50));
 await p.click('#sgok');await adv(p,3000);const s=await getS(p);ok('みちくさ','おさんぽ1回に かぞえる・つぎは 1時間後',s.wk===6&&!!s.walkAt&&s.sg.n===1&&/^おさんぽ：みちくさ/.test(s.log.map(x=>x.s).find(x=>/^おさんぽ：/.test(x))||'')&&!!s.dex.act.sg,'おさんぽ '+s.wk+'回 / '+JSON.stringify(s.sg));
 await p.click('button[data-a="walk"]');await p.click('button[data-sg]');await adv(p,300);const rec2=await p.textContent('#sgbd');ok('みちくさ','1時間いないは あそびだけ',/あそびだけ/.test(rec2),rec2.replace(/\s+/g,' ').slice(60,110));await p.click('#sgx');
 await c.close()}

// ===== ★ごとに ふえる おつまみ・おさけ =====
for(const [bb,stn,ok1] of [[650,1,['karaage','lemon']],[1330,3,['dashi','kan']]]){const t=JST('2026-12-13T19:00:00').getTime();const {c,p}=await boot(b,{time:t,seed:{...base(),b:bb,starN:stn,last:t}});
 await p.click('button[data-a="snack"]');const sn=await p.$$eval('#snk button[data-x]',l=>l.map(x=>[x.dataset.x,x.disabled,x.textContent]));await p.click('button[data-back]');
 await p.click('button[data-a="drink"]');const dr=await p.$$eval('#snk button[data-x]',l=>l.map(x=>[x.dataset.x,x.disabled,x.textContent]));
 const on=id=>[...sn,...dr].some(x=>x[0]===id&&!x[1]),lk=[...sn,...dr].filter(x=>x[1]).map(x=>x[2]);
 ok('★メニュー','★'+stn+'で '+ok1.join('・')+' が えらべる（つぎは ★'+(stn+1)+'で解放）',ok1.every(on)&&lk.length===2&&lk.every(x=>x.includes('★'+(stn+1)+'で解放')),'おつまみ '+sn.length+' / おさけ '+dr.length+' / '+lk.join(' '));
 if(stn===3){await p.click('button[data-x="kan"]');await adv(p,4000);const s=await getS(p);ok('★メニュー','熱かんを のむ（とっくりの器が のこる）',s.uts[s.uts.length-1]==='sake'&&/熱かん/.test(JSON.stringify(s.log.slice(0,4))),s.uts.slice(-2).join(','))}
 await c.close()}

// ===== ミニゲーム「はみがき」 =====
{const t=JST('2026-12-13T21:00:00').getTime();const {c,p}=await boot(b,{time:t,seed:{...base(),last:t}});
 await p.click('button[data-a="bath"]');const hbb=await p.isVisible('button[data-hb]');await p.click('button[data-hb]');await p.waitForTimeout(200);
 let h=await p.evaluate(()=>__hb());const box=await p.locator('#hbw').boundingBox();const P=(x,y)=>[box.x+x/160*box.width,box.y+y/160*box.height];
 ok('はみがき','おふろメニューから はじまる（よごれ10こ・30びょう）',hbb&&h.d.length===10&&h.left>19,'よごれ '+h.d.length+' / のこり '+h.left.toFixed(1));
 let shut=0;for(let i=0;i<50&&!shut;i++){await p.waitForTimeout(200);shut=(await p.evaluate(()=>__hb())).shut}await p.waitForTimeout(1300);await p.mouse.move(...P(48,69));await p.mouse.down();
 for(let k=0;k<400;k++){h=await p.evaluate(()=>__hb());if(!h||h.st!=='brush')break;if(h.shut)shut=1;const d=h.d.find(x=>x.hp>0);if(!d)break;for(let j=0;j<3;j++){await p.mouse.move(...P(d.x-7,d.y),{steps:4});await p.mouse.move(...P(d.x+7,d.y),{steps:4});await p.waitForTimeout(10)}}
 await p.mouse.up();await p.waitForTimeout(500);const tx=(await p.textContent('#hbbd')).replace(/\s+/g,' ');
 ok('はみがき','ゴシゴシで よごれが きえる（くちを とじる じゃまも）',/ピカピカ|きれい/.test(tx)&&shut===1,tx.slice(0,36)+' / とじた '+shut);
 await p.screenshot({path:D+'p7_brush.png'});await p.click('#hbok');await adv(p,4000);const s=await getS(p);
 ok('はみがき','おわると にっき・図鑑・思い出',s.br.n===1&&/はみがきを してあげた/.test(s.log.map(x=>x.s).join())&&!!s.dex.mem.brush1&&!!s.dex.act.brush,JSON.stringify(s.br));
 await c.close()}

// ===== ミニゲーム「おへや かたづけ」 =====
{const t=JST('2026-12-13T15:00:00').getTime();const {c,p}=await boot(b,{time:t,seed:{...base(),c:40,cans:4,last:t}});
 await p.click('button[data-a="clean"]');await p.click('button[data-td]');await p.click('button[data-tl="0"]');await p.waitForTimeout(100);
 const n0=await p.$$eval('#tdb .tdi',l=>l.length);
 const tap=i=>p.evaluate(i=>document.querySelector('#tdb .tdi[data-n="'+i+'"]').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true})),i);
 let m=await p.evaluate(()=>__td());const wrong=m.rest.find(j=>m.items[j]!==m.items[m.rest[0]]);await tap(m.rest[0]);await tap(wrong);await adv(p,400);m=await p.evaluate(()=>__td());
 ok('かたづけゲーム','ちがうものは 消えない',n0===12&&m.left===12,'アイテム '+n0+'こ / のこり '+m.left);
 for(let g=0;g<6;g++){m=await p.evaluate(()=>__td());if(!m||m.st!=='play')break;const a=m.rest[0],bb=m.rest.find(j=>j!==a&&m.items[j]===m.items[a]);await tap(a);await tap(bb);await adv(p,500)}
 await adv(p,600);const r=(await p.textContent('#tdbd')).replace(/\s+/g,' ');
 ok('かたづけゲーム','同じもの2つで消えて ぜんぶで クリア',/ピカピカ/.test(r),r.slice(0,40));
 await p.click('#tdok');await adv(p,4000);const s=await getS(p);
 ok('かたづけゲーム','クリアで きれい100・器も かたづく・きろく',s.c>=99&&s.cans===0&&s.td.n===1&&s.td.best[0]>0&&/へやを かたづけた/.test(s.log.map(x=>x.s).join()),'きれい '+Math.round(s.c)+' 器 '+s.cans+' '+JSON.stringify(s.td));
 await c.close()}

// ===== ミニゲーム「最高のハーッ チャレンジ」 =====
{const t=JST('2026-12-13T19:00:00').getTime();const {c,p}=await boot(b,{time:t,seed:{...base(),t:0,b:300,last:t}});
 const play=async(want,dr)=>{await p.click('button[data-a="drink"]');await p.click('button[data-mg]');await p.click('button[data-mx="'+dr+'"]');
  for(let r=0;r<3;r++){for(let i=0;i<600;i++){const hit=await p.evaluate(([r,want])=>{const m=__mg();if(m&&m.st==='play'&&!m.lock&&m.r===r&&(want?Math.abs(m.pos-m.c)<.02:Math.abs(m.pos-m.c)>.4)){document.querySelector('#mgt').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true}));return 1}},[r,want]);if(hit)break;await adv(p,8)}await adv(p,1000)}
  return (await p.textContent('#mgbd')).replace(/\s+/g,' ')};
 let r=await play(true,'beer');ok('ミニゲーム','3回ぴったりで「最高の ハーッ」',/最高の ハーッ/.test(r),r.slice(0,40));
 await p.click('#mgok');await adv(p,5200);const cut=await p.isVisible('#cut');await adv(p,9000);let s=await getS(p);
 ok('ミニゲーム','最高なら カットインが出て ほんとうに のむ',cut&&s.t>0&&s.mg.top===1&&s.mg.best===9&&/ハーッ チャレンジ/.test(s.log.map(x=>x.s).join()),'ほろよい '+Math.round(s.t)+' / '+JSON.stringify(s.mg));
 r=await play(false,'chu');ok('ミニゲーム','はずすと「むせた」',/むせた/.test(r),r.slice(0,30));await p.click('#mgx');await adv(p,2600);const bub=await p.textContent('#bub');await adv(p,5000);s=await getS(p);
 ok('ミニゲーム','むせた反応と きろく（ベストは のこる）',/ゲホッ|むせた/.test(bub)&&s.mg.n===2&&s.mg.best===9,'ふきだし「'+bub+'」 '+JSON.stringify(s.mg));
 await c.close()}

// ===== 5・6 保存と復元 =====
{const ctx=await b.newContext({viewport:{width:390,height:844},timezoneId:'Asia/Tokyo',serviceWorkers:'block'});
 let {p}=await boot(b,{ctx,time:T0,seed:base()});
 await p.click('button[data-a="bath"]');await p.click('button[data-bt]');await adv(p,3000);await p.click('button[data-a="snack"]');await p.click('button[data-x="eda"]');await adv(p,4000);
 const before=await getS(p);await p.close();
 // 閉じてから6時間後に開く
 const p2=await ctx.newPage();p2.on('pageerror',e=>errs.push(e.message));await p2.clock.install({time:T0+6*3600e3+60e3});await p2.goto(URL_);
 const pwVisible=await p2.isVisible('#pw').catch(()=>false);await p2.waitForSelector('#spr',{timeout:20000});await p2.waitForTimeout(500);
 const after=await getS(p2);
 ok('保存','閉じてもデータが残る',after.born===before.born&&after.ate&&after.ate.eda>=1,'生まれた日・食べたもの・なかよしが同じ（なかよし '+before.b+'→'+after.b+'）');
 ok('保存','2回目からはパスワード不要',!pwVisible);await p2.clock.runFor(1200);await p2.waitForTimeout(200);ok('復元','開いたら るすのあいだの記録が出る',await p2.isVisible('#away'),(await p2.textContent('#awsum')));if(await p2.isVisible('#away'))await p2.click('#awx');
 ok('復元','閉じていた時間の分 変化する',after.h<before.h,'6時間後 おなか '+before.h.toFixed(0)+'→'+after.h.toFixed(0));
 const awayVis=await p2.isVisible('#away');const today=Object.keys(after.dy||{}).sort().pop();const offl=(after.dy[today]||[]).filter(x=>x.at>before.last);
 ok('復元','留守中も おなか・ほろ酔い20キープ',after.h>=19.5&&after.t>=19.5&&!offl.some(x=>/ていた$/.test(x.s)),'h '+after.h.toFixed(0)+' t '+after.t.toFixed(0)+'／'+offl.map(x=>new Date(x.at).toLocaleTimeString('ja-JP',{timeZone:'Asia/Tokyo',hour:'2-digit',minute:'2-digit'})+' '+x.s).slice(0,4).join('／'));
 const ui=await p2.evaluate(()=>[...document.querySelectorAll('.chip .l')].map(e=>e.textContent).join(' '));
 ok('復元','画面の数値が保存データと一致',ui.includes(String(Math.round(after.h))),ui);
 // ねたまま閉じる→朝に開く
 await p2.click('button[data-a="sleep"]');await adv(p2,1500);const sl=await getS(p2);await p2.close();
 const p3=await ctx.newPage();p3.on('pageerror',e=>errs.push(e.message));await p3.clock.install({time:JST('2026-12-14T08:30:00').getTime()});await p3.goto(URL_);await p3.waitForSelector('#spr');await p3.waitForTimeout(500);
 const s3=await getS(p3);ok('復元','ねたまま閉じても朝には起きている',sl.sleep===true&&s3.sleep===false&&s3.e>sl.e,'げんき '+sl.e.toFixed(0)+'→'+s3.e.toFixed(0));
 await ctx.close()}

// ===== 7 はみ出し =====
const DEV=[['iPhone SE(初代)',devices['iPhone SE']],['iPhone SE(第3世代)',{viewport:{width:375,height:667},isMobile:true,hasTouch:true,deviceScaleFactor:2}],['iPhone 13 mini',devices['iPhone 13 Mini']],['iPhone 15',devices['iPhone 15']],['iPhone 15 Pro Max',devices['iPhone 15 Pro Max']],['Pixel 7',devices['Pixel 7']],['Galaxy S24(360×780)',{viewport:{width:360,height:780},isMobile:true,hasTouch:true,deviceScaleFactor:3}],['Galaxy S9+',devices['Galaxy S9+']]];
for(const [n,dv] of DEV){const {c,p}=await boot(b,{time:T0,seed:base(),dev:dv});
 const m=await p.evaluate(()=>({sw:document.documentElement.scrollWidth,sh:document.documentElement.scrollHeight,w:innerWidth,h:innerHeight}));
 await p.click('#more');await p.waitForTimeout(300);const sh=await p.evaluate(()=>{const e=document.querySelector('#sheet .sh-in')||document.querySelector('#sheet');const r=e.getBoundingClientRect();return {r:r.right<=innerWidth+1&&r.left>=-1,sw:document.documentElement.scrollWidth}});await p.click('#shx').catch(()=>{});await p.waitForTimeout(200);
 await p.click('#albb');await p.waitForTimeout(300);const al=await p.evaluate(()=>{const r=document.querySelector('#album').getBoundingClientRect();return r.right<=innerWidth+1&&document.documentElement.scrollWidth<=innerWidth});
 ok('はみ出し',n+' '+m.w+'×'+m.h,m.sw<=m.w&&m.sh<=m.h&&sh.r&&sh.sw<=m.w&&al,'横 '+(m.sw<=m.w?'OK':'NG')+' / 縦 '+(m.sh<=m.h?'1画面':'はみ出し '+(m.sh-m.h)+'px')+' / くわしく・アルバムも画面内');
 await c.close()}

// ===== 8 画像 =====
{const {c,p}=await boot(b,{time:T0,seed:base()});
 const res=await p.evaluate(async()=>{const urls={...Object.fromEntries(Object.entries(window.__S||{}).map(([k,v])=>['sprite:'+k,v])),...Object.fromEntries(Object.entries(window.__A||{}).map(([k,v])=>['asset:'+k,v]))};const bad=[];let n=0;
  await Promise.all(Object.entries(urls).map(([k,u])=>new Promise(r=>{if(/\.mp3$/.test(k)){fetch(u).then(x=>x.arrayBuffer()).then(ab=>new (window.AudioContext||window.webkitAudioContext)().decodeAudioData(ab)).then(au=>{n++;if(!(au.duration>1))bad.push(k);r()},()=>{bad.push(k);r()});return}const i=new Image();i.onload=()=>{n++;if(!i.naturalWidth)bad.push(k);r()};i.onerror=()=>{bad.push(k);r()};i.src=u})));
  const shown=[...document.querySelectorAll('svg image')].map(e=>e.getAttribute('href')).filter(Boolean);
  return {n,total:Object.keys(urls).length,bad,shown:shown.length,unknown:shown.filter(h=>!Object.values(urls).includes(h)&&!h.startsWith('data:')).length,sp:Object.keys(window.__S||{}).length}});
 ok('画像','キャラクター画像 '+res.sp+'枚・素材すべて読みこめる',res.bad.length===0,res.n+'/'+res.total+'件OK'+(res.bad.length?' NG:'+res.bad.join(','):''));
 ok('画像','画面に出ている画像に欠けがない',res.unknown===0,'表示中 '+res.shown+'枚');
 // 食べ物・飲み物メニューの画像
 for(const m of ['snack','oyatsu','drink']){await p.click(`button[data-a="${m}"]`);await p.waitForTimeout(300);const r=await p.$$eval('#snk img',a=>a.map(i=>i.complete&&i.naturalWidth>0));ok('画像','メニュー画像（'+{snack:'おつまみ',oyatsu:'おやつ',drink:'おさけ'}[m]+'）',r.length>0&&r.every(Boolean),r.filter(Boolean).length+'/'+r.length);await p.click('button[data-back]');await p.waitForTimeout(200)}
 await c.close()}

// ===== 9 アルバム =====
{const t=JST('2026-12-13T20:00:00').getTime();const {c,p}=await boot(b,{time:t,seed:{...base(),last:t,born:t-864e5}});
 const rateOf=async tb=>{await p.click(`#tabs button[data-t="${tb}"]`);await p.waitForTimeout(200);return (await p.textContent('#albody').catch(()=>'')).match(/あつめた (\d+) \/ (\d+)/)?.slice(1).map(Number)||null};
 await p.click('#albb');await p.waitForTimeout(300);const r0={};for(const tb of ['ex','food','act','mem'])r0[tb]=await rateOf(tb);await p.click('#alx');
 await p.click('button[data-a="snack"]');await p.click('button[data-x="yaki"]').catch(async()=>{await p.click('button[data-x="kaki"]')});await adv(p,4000);
 await p.click('button[data-a="drink"]');await p.click('button[data-x="hb"]');await adv(p,4000);
 await p.click('button[data-a="bath"]');await p.click('button[data-bt]');await adv(p,3500);await p.click('button[data-a="play"]');await adv(p,4500);await p.click('button[data-a="walk"]');await p.click('button[data-wl]');await adv(p,8000);
 await p.click('#albb');await p.waitForTimeout(300);const r1={};for(const tb of ['ex','food','act','mem'])r1[tb]=await rateOf(tb);
 const nm={ex:'表情',food:'たべもの',act:'こうどう',mem:'思い出'};
 for(const tb of ['ex','food','act'])ok('アルバム',nm[tb]+'が登録される',r1[tb]&&r0[tb]&&r1[tb][0]>r0[tb][0],r0[tb]?.[0]+' → '+r1[tb]?.[0]+' / '+r1[tb]?.[1]);
 ok('アルバム','思い出の一覧',!!r1.mem,r1.mem?.[0]+' / '+r1.mem?.[1]);
 await p.click('#tabs button[data-t="diary"]');await p.waitForTimeout(200);const di=await p.textContent('#albody');
 ok('アルバム','今日の日記に記録',/おふろ|ドラム缶/.test(di)&&/おさんぽ/.test(di),di.replace(/\s+/g,' ').slice(0,90)+'…');
 await p.screenshot({path:D+'p7_album.png'});
 await p.reload();await p.waitForSelector('#spr');await p.click('#albb');await p.waitForTimeout(300);const r2=await rateOf('act');ok('アルバム','開き直しても登録が残る',r2&&r2[0]===r1.act[0],r2?.[0]+' / '+r2?.[1]);
 await c.close()}

ok('全体','エラーが出ていない',errs.length===0,errs.slice(0,5).join(' | '));
fs.writeFileSync(D+'p7_result.json',JSON.stringify(R,null,1));
console.log('\n合計',R.length,'件 / 成功',R.filter(x=>x.pass).length,'/ 失敗',R.filter(x=>!x.pass).length);
await b.close()})().catch(e=>{console.error('CRASH',e);process.exit(1)});
