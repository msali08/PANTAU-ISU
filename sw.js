// Ambil dari jaringan dulu; kalau offline, pakai salinan terakhir.
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;u.search='';
e.respondWith(fetch(e.request).then(r=>{if(r.ok){const c=r.clone();e.waitUntil(caches.open('pantau-1').then(k=>k.put(u.href,c)))}return r}).catch(()=>caches.match(u.href).then(r=>r||Response.error())))});
