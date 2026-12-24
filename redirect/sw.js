// Retires the offline copy of the old site. Saved sheets and history are not in it: the
// browser keeps them for lpts1011.github.io, where the new site finds them.
const destination = "https://lpts1011.github.io/Integral-Calculator/";
self.addEventListener("install", (event) => event.waitUntil(self.skipWaiting()));
self.addEventListener("activate", (event) => {
  event.waitUntil((async () => {
    await self.clients.claim();
    for (const name of await caches.keys()) {
      if (name.startsWith("icweb-")) await caches.delete(name);
    }
    await self.registration.unregister();
  })());
});
self.addEventListener("fetch", (event) => {
  const {request} = event;
  if (request.mode === "navigate" && request.url.startsWith(self.registration.scope)) {
    event.respondWith(Response.redirect(destination + new URL(request.url).search, 302));
  }
});
