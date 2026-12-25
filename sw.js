/* Service Worker "Mate Stelle": l'app funziona anche senza internet.
   Quando aggiorni index.html cambia il numero di versione qui sotto. */
const CACHE = "mate-stelle-v18";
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
  // File dell'app: sempre dalla rete con un parametro sempre diverso, così né il browser né la rete di GitHub
  // (che tiene le copie per 10 minuti) possono dare una versione vecchia. Senza internet: la copia salvata.
  let net;
  if (url.origin === location.origin) {
    const fresh = new URL(url.href); fresh.searchParams.set("_", Date.now());
    net = fetch(fresh.href, { cache: "no-store" });
  } else net = fetch(e.request);
  e.respondWith(net.then(res => {
    if (res.ok && (url.origin === location.origin || /fonts\.(googleapis|gstatic)\.com$/.test(url.hostname))) {
      const copy = res.clone(); caches.open(CACHE).then(c => c.put(e.request, copy));
    }
    return res;
  }).catch(() => caches.match(e.request, { ignoreSearch: true }).then(r => r || caches.match("./index.html"))));
});
