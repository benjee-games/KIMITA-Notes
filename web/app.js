const note = document.querySelector('#note');
const status = document.querySelector('#status');
const save = document.querySelector('button');
const offline = document.querySelector('#offline');

async function init() {
  const request = indexedDB.open('kimita-notes', 1);
  request.onupgradeneeded = () => request.result.createObjectStore('notes');
  request.onblocked = () => status.textContent = 'Bitte andere App-Fenster schließen.';
  const db = await new Promise((resolve, reject) => {
    request.onsuccess = () => resolve(request.result);
    request.onerror = () => reject(request.error);
  });
  db.onversionchange = () => db.close();

  function access(value) {
    return new Promise((resolve, reject) => {
      const reading = value === undefined;
      const tx = db.transaction('notes', reading ? 'readonly' : 'readwrite');
      const store = tx.objectStore('notes');
      const operation = reading ? store.get('draft') : store.put(value, 'draft');
      tx.oncomplete = () => resolve(operation.result);
      tx.onabort = () => reject(tx.error);
    });
  }

  note.value = await access() ?? '';
  note.disabled = false;
  status.textContent = note.value ? 'Lokal gespeichert' : 'Bereit';
  note.oninput = () => {
    save.disabled = false;
    status.textContent = 'Ungespeicherte Änderungen';
  };
  save.onclick = async () => {
    save.disabled = note.readOnly = true;
    try {
      await access(note.value);
      status.textContent = 'Lokal gespeichert';
    } catch {
      status.textContent = 'Speichern fehlgeschlagen. Text bitte sichern.';
      save.disabled = false;
    } finally {
      note.readOnly = false;
    }
  };
}

init().catch(() => {
  status.textContent = 'Lokaler Speicher nicht verfügbar. Bitte Browser-Einstellungen prüfen.';
});

if ('serviceWorker' in navigator) {
  navigator.serviceWorker.register('./sw.js')
    .then(() => navigator.serviceWorker.ready)
    .then(() => offline.textContent = '● Offline verfügbar')
    .catch(() => offline.textContent = 'Offlinebetrieb nicht verfügbar');
}
