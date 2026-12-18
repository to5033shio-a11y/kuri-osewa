// 更新するたびに番号を上げる（古い画面が残らないように）
const CACHE='kuri-osewa-v25';
const ASSETS=['./','index.html','manifest.webmanifest','payload.bin','icons/icon-192.png','icons/icon-512.png','icons/maskable-512.png','icons/apple-touch-icon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(ASSETS.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;
  const u=new URL(r.url);
  if(r.mode==='navigate'){
    e.respondWith(fetch(r).then(res=>{const c=res.clone();caches.open(CACHE).then(x=>x.put('index.html',c));return res}).catch(()=>caches.match('index.html')));return;
  }
  if(u.origin===location.origin){
    e.respondWith(caches.match(r).then(hit=>hit||fetch(r).then(res=>{if(res.ok){const c=res.clone();caches.open(CACHE).then(x=>x.put(r,c))}return res})));return;
  }
  // フォントなど外部ファイル：キャッシュを先に返し、裏で更新
  e.respondWith(caches.open(CACHE).then(x=>x.match(r).then(hit=>{const net=fetch(r).then(res=>{x.put(r,res.clone());return res}).catch(()=>hit);return hit||net})));
});
