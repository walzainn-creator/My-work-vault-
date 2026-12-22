css=open('style.css',encoding='utf8').read();js=open('app.js',encoding='utf8').read();assert '</script' not in js
sig='';d=.15
for c in 'WAIL ELZAIN':
    if c==' ':sig+='<i class="gap"></i>'
    else: sig+=f'<i style="animation-delay:{d:.2f}s">{c}</i>';d+=.06
import os;os.makedirs('out',exist_ok=True)
open('out/index.html','w',encoding='utf8').write(f'''<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>خزنة أعمالي</title>
<meta name="robots" content="noindex"><meta name="referrer" content="no-referrer"><meta name="theme-color" content="#050405"><link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-192.png"><meta name="apple-mobile-web-app-title" content="خزنة أعمالي">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap">
<style>
{css}</style></head><body>
<div id="sp"><div class="hi">هلا والله وغلا</div><div class="h2">أبو فارس</div><div class="hs">حيّاك الله، شغلك محفوظ ومرتّب</div><div class="an"><img src="icon-192.png" alt="">خزنة أعمالي</div><div id="wz" aria-label="Designed by Wail Elzain"><div class="by">DESIGNED BY</div><div class="nm" aria-hidden="true">{sig}</div><div class="ln"></div></div></div>
<main id="app"></main><nav aria-label="الأقسام"><div></div></nav><dialog id="d"></dialog><div id="toast" popover="manual" role="status"></div>
<script>
{js}</script></body></html>
''')
open('out/manifest.webmanifest','w',encoding='utf8').write('{"id":"./","name":"خزنة أعمالي","short_name":"خزنة أعمالي","start_url":"./","scope":"./","display":"standalone","dir":"rtl","lang":"ar","background_color":"#050405","theme_color":"#050405","icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]}')
open('out/sw.js','w',encoding='utf8').write('''// خزنة أعمالي: تعمل دون إنترنت. Design Wail Elzain
// تحذف ذاكرتها القديمة فقط، ولا تلمس ذاكرة التطبيقات الأخرى على نفس النطاق.
const C='wzk-v2',F='wzk-fonts',CORE=['./','manifest.webmanifest','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(CORE.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('wzk-')&&x!==C&&x!==F).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET')return;
 const font=/^fonts\\.(googleapis|gstatic)\\.com$/.test(u.hostname);if(!font&&u.origin!==location.origin)return;
 const key=r.mode==='navigate'?new URL('./',self.registration.scope).href:r;
 e.respondWith(caches.open(font?F:C).then(async c=>{const hit=await c.match(key);const net=fetch(r.mode==='navigate'?new Request(key,{cache:'no-cache'}):r).then(x=>{if(x.ok||x.type==='opaque')c.put(key,x.clone());return x});if(hit){e.waitUntil(net.catch(()=>{}));return hit}return net}))});
''')
