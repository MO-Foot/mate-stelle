/* Service Worker "Mate Stelle": l'app funziona anche senza internet.
   Quando aggiorni index.html cambia il numero di versione qui sotto. */
const CACHE = "mate-stelle-v16";
const IMG_CACHE = "mate-stelle-img";
const SHELL = ["./", "./index.html", "./manifest.json", "./icon-192.png", "./icon-512.png", "./favicon.svg", "./favicon-32.png", "./apple-touch-icon.png", "./unicorno-gloria.svg", "./avatar-gloria.svg",
  "./figurine/capretta.svg", "./figurine/coniglietto.svg", "./figurine/lupo-grigio.svg", "./figurine/lupo-marrone.svg", "./figurine/maialino.svg", "./figurine/orsa.svg", "./figurine/orso-forzuto.svg", "./figurine/panda.svg", "./figurine/pinguino.svg", "./figurine/riccio.svg", "./figurine/scoiattolo.svg", "./figurine/volpe.svg"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(
    keys.filter(k => k !== CACHE && k !== IMG_CACHE).map(k => caches.delete(k))
  )).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const url = new URL(e.request.url);
  if (e.request.method !== "GET") return;
  // Foto delle figurine (Wikimedia): prima dalla cache, così le figurine già viste restano offline.
  if (/wikimedia\.org$/.test(url.hostname)) {
    e.respondWith(caches.open(IMG_CACHE).then(async c => {
      const hit = await c.match(e.request);
      if (hit) return hit;
      const res = await fetch(e.request);
      if (res.ok || res.type === "opaque") c.put(e.request, res.clone());
      return res;
    }));
    return;
  }
  // App e font: prova la rete, se manca usa la copia salvata.
  // Per i file dell'app chiedo sempre la versione nuova (senza cache del browser), così gli aggiornamenti arrivano subito.
  const net = url.origin === location.origin ? fetch(url.href, { cache: "no-cache" }) : fetch(e.request);
  e.respondWith(net.then(res => {
    if (res.ok && (url.origin === location.origin || /fonts\.(googleapis|gstatic)\.com$/.test(url.hostname))) {
      const copy = res.clone(); caches.open(CACHE).then(c => c.put(e.request, copy));
    }
    return res;
  }).catch(() => caches.match(e.request).then(r => r || caches.match("./index.html"))));
});
