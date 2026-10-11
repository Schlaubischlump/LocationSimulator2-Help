---json
{
  "metadata": {
    "title": ["Entwickler-Images"],
    "summary": ["Lade Entwickler-Images für physische Geräte, prüfe sie, importiere eigene oder entferne installierte Images."],
    "tags": ["Einstellungen", "Entwickler-Image", "Download", "Import", "physisches Gerät", "personalisiert", "klassisch", "Cryptex"]
  },
  "navigation": {"order": 2}
}
---

Unter **Einstellungen › Entwickler-Images** kannst du die Dateien laden, prüfen, importieren oder entfernen, die zur Vorbereitung physischer Geräte benötigt werden.

## Installierte und verfügbare Images

Der Bereich trennt vollständige Pakete in der lokalen Bibliothek von LocationSimulator von Paketen, die geladen werden können. Die Plattformauswahl bietet derzeit iOS an.

**Installiert** bedeutet, dass die Dateien dort gespeichert sind, wo LocationSimulator ausgeführt wird. Der Eintrag zeigt nicht, welches Image auf einem verbundenen Gerät aktiv ist. Ein Download in den Einstellungen installiert das Paket nicht auf einem physischen Gerät. Das Löschen eines Eintrags entfernt auch kein bereits auf dem Gerät aktives Image.

- **Cryptex** und **Personalisiert** sind getrennte Einträge und können beide geladen werden. Jedes Paket wird für die unterstützten iOS-Versionen verwendet, die das jeweilige Format benötigen.
- **Klassische** Einträge sind durch ihre Betriebssystemversion gekennzeichnet.
- Wähle **Laden**, um ein verfügbares Paket zu laden. Die Taste wird durch einen Fortschrittsring mit einer Abbruchfunktion ersetzt.
- Sobald alle erforderlichen Dateien geladen und geprüft wurden, erscheint das Paket unter **Installiert** mit seiner Größe.
- Verwende die Löschtaste neben einem installierten Paket, um dessen lokale Dateien nach einer Bestätigung zu entfernen. Der zugehörige Katalogeintrag kann danach erneut geladen werden.

<figure class="help-figure">
<img src="images/diskimages_preferences.png" alt="Einstellungen für Entwickler-Images mit den Bereichen Installiert und Verfügbar">
<figcaption>Installierte Einträge beschreiben die lokale Bibliothek, nicht die Installation auf dem verbundenen Gerät.</figcaption>
</figure>

Downloads werden zunächst in einem temporären Bereich gespeichert. Bevor ein Paket in die Bibliothek übernommen wird, müssen alle erforderlichen Dateien vorhanden und nicht leer sein. Cryptex-Manifeste und vorhandene Prüfsummen werden beim Laden der Dateien für die Installation überprüft.

## Gemeinsame Downloads mit der Gerätevorbereitung

LocationSimulator verwendet pro Paket einen gemeinsamen Download. Lädt die Gerätevorbereitung bereits Cryptex und du wählst in den Einstellungen für Cryptex **Laden**, verwenden beide denselben Download. Ein Abbruch beendet ihn für alle beteiligten Vorgänge, einschließlich der Gerätevorbereitung.

Eine bereits geöffnete Einstellungsseite zeigt den Fortschritt eines durch die Gerätevorbereitung gestarteten Downloads nicht automatisch an. Sie aktualisiert ihre Liste auch nicht automatisch, wenn dieser Download endet. Mit **Laden** kannst du einem laufenden Download folgen und seinen Fortschritt anzeigen. Beim erneuten Öffnen des Bereichs wird die Bibliothek neu geladen.

LocationSimulator aktualisiert den Katalog regelmäßig und behält eine gültige zwischengespeicherte Kopie für die Offlineverwendung. Fehlt Cryptex in einem älteren Katalog, ergänzt die App den Eintrag aus dem mitgelieferten Katalog. Ist ein benötigtes Paket nicht verfügbar, verwende **Image manuell hinzufügen …**.

## Image manuell importieren

Wähle **Image manuell hinzufügen …**, das Image-Format und anschließend alle erforderlichen Dateien:

- Ein **klassisches** Image benötigt `DeveloperDiskImage.dmg`, `DeveloperDiskImage.dmg.signature` und die passende Betriebssystemversion.
- Ein **personalisiertes** Image benötigt `Image.dmg`, `Image.dmg.trustcache` und `BuildManifest.plist`.
- Ein **Cryptex-Image** benötigt `Image.dmg`, `Image.dmg.trustcache`, `BuildManifest.plist`, `Image.dmg.cryptex_info` und `Image.dmg.root_hash`.

<figure class="help-figure">
<img src="images/add_diskimages.png" alt="Manueller Image-Import mit Steuerelementen zur Dateiauswahl">
<figcaption>Wähle alle erforderlichen Dateien aus demselben Paket aus, bevor du das Image hinzufügst.</figcaption>
</figure>

Verwende Dateien aus einer vertrauenswürdigen Quelle und bewahre jeden Dateisatz zusammen auf. Beim Import wird geprüft, ob alle erforderlichen Dateien vorhanden und nicht leer sind. Beim Laden für die Installation muss ein Cryptex-Paket eine gültige Cryptex-Build-Identität enthalten und mit vorhandenen Prüfsummen im Manifest übereinstimmen. Personalisierte Dateien und Cryptex-Dateien sind nicht austauschbar. Ist ein vollständiges Paket mit derselben Identität bereits in der Bibliothek vorhanden, wird der Import abgelehnt. Lösche den vorhandenen Eintrag zuerst, wenn du ihn ersetzen möchtest.

## Beschädigtes oder veraltetes Image ersetzen

Um lokale Dateien zu ersetzen, lösche den installierten Eintrag und lade ihn erneut mit **Laden**. Dadurch wird kein bereits auf dem physischen Gerät aktives Image ersetzt.

Meldet die Gerätevorbereitung einen Installationsfehler, wähle **Aktualisieren und erneut versuchen**. Die App lädt und prüft zunächst neue kompatible Dateien. Anschließend entfernt sie das aktive Image vom Gerät und installiert das neue Paket. Schlägt der Download fehl, bleibt das aktive Image auf dem Gerät erhalten.

Den vollständigen Geräteablauf findest du unter [Physisches Gerät vorbereiten](../order-1-get-started/topic-2-developerdiskimage.html).
