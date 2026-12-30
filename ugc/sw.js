// Influvia UGC bildirimi. İçerik sunucudan gelmez; isim ve marka bilgisi bildirim sunucularından geçmez.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (e) => e.waitUntil(self.clients.claim()));
self.addEventListener('push', (e) => e.waitUntil(self.registration.showNotification('Influvia UGC', { body: 'Yeni bir gelişme var. Bakmak için dokun.', icon: '../assets/icon-192.png', tag: 'ugc', renotify: true })));
self.addEventListener('notificationclick', (e) => {
  e.notification.close();
  const adres = self.registration.scope;
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then((l) => {
    // Creator ya da marka linki açık olan sekmeye dokunulmaz.
    const acik = l.find((c) => c.url.startsWith(adres) && !/#[cm]-/.test(c.url));
    return acik ? acik.focus() : self.clients.openWindow(adres);
  }));
});
