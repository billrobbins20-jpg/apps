// Bump SHELL when the app changes; bump VOICES (here and in index.html) when the recordings change.
const SHELL='basico-shell-1',VOICES='basico-voices-1',F=['./','index.html','data.json','audio/index.json','manifest.json','outfit.woff2','icon-180.png','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(SHELL).then(c=>c.addAll(F.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('basico-')&&k!==SHELL&&k!==VOICES).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request)))});
