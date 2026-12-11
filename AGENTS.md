# Verbindliche Regeln für KIMITA Notes

- Auf einem separaten Branch arbeiten. Änderungen per Pull Request an main vorlegen. Mike verantwortet Architektur und Review, Dirk Koordination und Dokumentation, Benjee die Projektleitung. Kein selbstständiger Merge oder Deployment.
- Nur lokale HTML-, CSS- und JavaScript-Dateien und Browser-APIs einsetzen. Keine externen Laufzeitabhängigkeiten, kostenpflichtigen Dienste, Telemetrie oder personenbezogenen Daten. Ausschließlich synthetische Testtexte verwenden.
- Notizen nur lokal in IndexedDB speichern. Erfolg erst nach Transaktionsabschluss anzeigen. Schemaänderungen und Rücknahme mit Mike abstimmen.
- Bedienung per Tastatur, sichtbaren Fokus, deutsche Beschriftungen und mobile Darstellung erhalten.
- Bei Änderungen in web/ Cache-Version und Ressourcenliste prüfen. Nur eigene Caches entfernen.
- Vor dem Review die Tests aus README.md ausführen, Fehler und offene Prüfungen dokumentieren. README und CHANGELOG aktuell halten.
