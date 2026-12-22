// خزنة أعمالي: تعمل دون إنترنت. Design Wail Elzain
// تحذف ذاكرتها القديمة فقط، ولا تلمس ذاكرة التطبيقات الأخرى على نفس النطاق.
const C='wzk-v2',F='wzk-fonts',CORE=['./','manifest.webmanifest','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(CORE.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('wzk-')&&x!==C&&x!==F).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET')return;
 const font=/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname);if(!font&&u.origin!==location.origin)return;
 const key=r.mode==='navigate'?new URL('./',self.registration.scope).href:r;
 e.respondWith(caches.open(font?F:C).then(async c=>{const hit=await c.match(key);const net=fetch(r.mode==='navigate'?new Request(key,{cache:'no-cache'}):r).then(x=>{if(x.ok||x.type==='opaque')c.put(key,x.clone());return x});if(hit){e.waitUntil(net.catch(()=>{}));return hit}return net}))});
