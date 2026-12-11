# KIMITA Notes 0.1.0

Eine installierbare, deutschsprachige Web-App für eine einzelne lokale Notiz.
Die Dateien in `web/` laufen ohne Build, externe Bibliotheken, Konto oder Backend.
Keine Analyse- oder Synchronisierungsdienste. Bitte nur sachliche Testtexte ohne personenbezogene Daten verwenden.

## Lokal starten und installieren

Im Projektverzeichnis mit Python 3 ausführen.

```sh
python3 -m http.server 3000 --bind 127.0.0.1 --directory web
```

1. Im normalen Browserprofil `http://127.0.0.1:3000/` öffnen. Service Worker brauchen einen sicheren Kontext wie Loopback oder HTTPS.
2. Auf „Offline verfügbar“ warten. Im Menü von Chrome oder Edge die Option zur Installation als App auswählen und bestätigen. Die Option hängt von Browser und Plattform ab.
3. Testtext eingeben, „Speichern“ drücken und „Lokal gespeichert“ abwarten. Fenster schließen, Server mit Strg+C stoppen und App erneut öffnen. Die Notiz sollte offline sichtbar sein.

Der Service Worker hält ausschließlich App-Dateien im Cache. Nach Änderungen
die Cache-Version in `web/sw.js` erhöhen und alle App-Fenster nach dem Update schließen.
IndexedDB verwendet Datenbank `kimita-notes`, Version 1, Store `notes`, Schlüssel `draft`.
Der letzte Speichervorgang überschreibt die Notiz auch bei mehreren Tabs.
Zum Leeren den gesamten Text entfernen und speichern. Ungespeicherte Eingaben gehen
beim Schließen verloren. Der Speicher ist an Browserprofil und Origin einschließlich Port gebunden.
Browserbereinigung kann die Notiz löschen. Es gibt keine Sicherung oder Verschlüsselung durch die App.

## Tests

Bei vorhandenem Python 3, Playwright und Chromium genügt `python3 tests/pwa.py -v`.
Für eine neue lokale Testumgebung unter Linux mit Python 3 und venv genügt folgende Befehlsfolge.

```sh
python3 -m venv /tmp/kimita-venv
. /tmp/kimita-venv/bin/activate
python -m pip install playwright
python -m playwright install chromium
python tests/pwa.py -v
```

Nur die Tests benötigen Playwright. Sie starten selbst einen lokalen Server mit freiem Port und temporäre Profile. Ein vorhandenes `chromium` im PATH hat Vorrang.
Die Prüfergebnisse stehen in [PRUEFUNG.md](PRUEFUNG.md).

## Rollback

Vor dem Merge den PR schließen und im sauberen Checkout zum bisherigen Branch wechseln.
Nach einem späteren Merge einen separaten Rücknahme-Branch von main erstellen.
Für einen Merge-Commit `git revert -m 1 <Merge-SHA>`, für einen Squash-Commit
`git revert <Squash-SHA>` verwenden. Diff gegen den Ausgangsstand prüfen
und erneut zum Review vorlegen. Vor 0.1.0 existierte nur die README.

Lokal zuerst benötigten Text sichern. App-Fenster schließen, im Browser für
den Test-Origin unter Anwendung → Service Workers den KIMITA-Worker abmelden
und unter Cache Storage nur den passenden Cache mit Präfix `kimita-notes:` entfernen.
App über das Browsermenü deinstallieren, ohne Websitedaten zu löschen.
Die Datenbank nur bei gewünschtem Datenverlust separat löschen.
Ein Git-Revert allein entfernt keine Browserdaten.
