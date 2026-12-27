import os,glob,hashlib,json,datetime,zoneinfo
import cairosvg
# Fabrique l'application installable à la racine du dépôt, à partir de source/index.html.
src=os.path.dirname(os.path.abspath(__file__));out=os.path.dirname(src)
h=open(src+'/index.html',encoding='utf8').read()
tete='''<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icone-192.png">
<meta name="theme-color" content="#06170f">
<meta name="description" content="Notes manuscrites au stylet, rangées par matière, utilisables sans réseau.">'''
assert h.count('<!--APPLI-->')==1
d=datetime.datetime.now(zoneinfo.ZoneInfo('Europe/Paris'));mois='janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()
h=h.replace('<!--APPLI-->',tete+f"\n<script>window.VERSION_CAHIER='{d.day} {mois[d.month-1]}, {d.hour} h {d.minute:02d}'</script>")
fin='''<script>
if('serviceWorker'in navigator){
  let avant=!!navigator.serviceWorker.controller;
  navigator.serviceWorker.register('sw.js',{updateViaCache:'none'}).then(r=>{const v=()=>r.update().catch(()=>{});document.addEventListener('visibilitychange',()=>{if(!document.hidden)v()});setInterval(v,1800000)});
  navigator.serviceWorker.addEventListener('controllerchange',()=>{if(avant)dispatchEvent(new Event('cahier-maj'));avant=true});
}
navigator.storage?.persist?.();
</script>
</body>'''
i=h.rindex('</body>');h=h[:i]+fin+h[i+7:]
open(out+'/index.html','w',encoding='utf8').write(h)
def ic(n,m):
    k=1-2*m
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" fill="#0a2219"/><g transform="translate({512*m} {512*m}) scale({k})"><rect x="112" y="70" width="288" height="372" rx="14" fill="#a9bfb4" transform="rotate(5 256 256)"/><rect x="112" y="70" width="288" height="372" rx="14" fill="#fff"/><path d="M160 158c22-34 40-34 48-8s22 26 36 0 30-28 42-2 24 24 42-4" fill="none" stroke="#0a2219" stroke-width="15" stroke-linecap="round"/><ellipse cx="256" cy="292" rx="96" ry="62" fill="none" stroke="#e8552b" stroke-width="17" stroke-linecap="round" stroke-dasharray="430 60"/><path d="M206 296h64M206 296h100" stroke="#0a2219" stroke-width="15" stroke-linecap="round"/></g></svg>'''
    cairosvg.svg2png(bytestring=svg.encode(),write_to=f'{out}/{n}',output_width=512 if '512' in n or 'masque' in n else 192)
ic('icone-192.png',0);ic('icone-512.png',0);ic('icone-masque.png',.1)
json.dump({"name":"Cahier au stylet","short_name":"Cahier","lang":"fr","start_url":"./","scope":"./","display":"standalone","orientation":"any","background_color":"#0a2219","theme_color":"#06170f","description":"Notes manuscrites au stylet, rangées par matière, utilisables sans réseau.","icons":[{"src":"icone-192.png","sizes":"192x192","type":"image/png"},{"src":"icone-512.png","sizes":"512x512","type":"image/png"},{"src":"icone-masque.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},open(out+'/manifest.webmanifest','w'),ensure_ascii=False,indent=1)
l=sorted(['index.html','manifest.webmanifest','icone-192.png','icone-512.png','icone-masque.png']+[os.path.relpath(p,out) for p in glob.glob(out+'/lib/**/*',recursive=True) if os.path.isfile(p)])
v=hashlib.sha1(b''.join(open(out+'/'+p,'rb').read() for p in l)).hexdigest()[:10]
open(out+'/sw.js','w').write('''const V='cahier-%s',F=%s;
addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(F.map(u=>new Request(u,{cache:'reload'})))).then(()=>skipWaiting()))});
addEventListener('activate',e=>{e.waitUntil(caches.keys().then(l=>Promise.all(l.filter(k=>k.startsWith('cahier-')&&k!==V).map(k=>caches.delete(k)))).then(()=>clients.claim()))});
addEventListener('fetch',e=>{
  const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
  if(e.request.mode==='navigate'){                 // page : réseau d'abord (mises à jour), copie locale si rien en 2,5 s
    e.respondWith((async()=>{const loc=await caches.match('./');const net=fetch(e.request).then(r=>{if(r.ok){const c=r.clone();caches.open(V).then(k=>k.put('./',c))}return r});
      if(!loc)return net;net.catch(()=>{});return Promise.race([net.catch(()=>loc.clone()),new Promise(r=>setTimeout(()=>r(loc.clone()),2500))])})());return}
  e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request)));
});
'''%(v,json.dumps(['./']+[p for p in l if p!='index.html'])))
open(out+'/.nojekyll','w').write('')
print(v,len(l),'fichiers')
