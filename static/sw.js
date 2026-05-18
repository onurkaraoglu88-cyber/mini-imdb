self.addEventListener("install", (event) => {
    console.log("Service Worker yüklendi");
});

self.addEventListener("fetch", (event) => {
    // Şimdilik basit pass-through
    event.respondWith(fetch(event.request));
});
