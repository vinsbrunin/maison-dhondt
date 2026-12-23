// Réseau d'abord : prix et agenda toujours à jour ; copie locale si hors ligne.
const C='dhondt-2';
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(clients.claim()));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
 e.respondWith((async()=>{const c=await caches.open(C);
  if(/\/(img|fonts)\//.test(u.pathname)){const h=await c.match(e.request);if(h)return h}
  try{const r=await fetch(e.request);if(r.ok)c.put(e.request,r.clone());return r}catch(x){const h=await c.match(e.request);if(h)return h;throw x}})())});
