---json
{
  "metadata": {
    "title": ["Entwickler-Images"],
    "summary": ["Lade Entwickler-Images für physische Geräte, prüfe sie, importiere eigene oder entferne installierte Images."],
    "tags": ["Einstellungen", "Entwickler-Image", "Download", "Import", "physisches Gerät", "personalisiert", "klassisch"]
  },
  "navigation": {"order": 2}
}
---

Unter **Einstellungen › Entwickler-Images** kannst du die Dateien laden, prüfen, importieren oder entfernen, über die LocationSimulator mit physischen Geräten kommuniziert.

## Installierte und verfügbare Images

Wähle ein Betriebssystem aus, um dessen Katalog anzuzeigen. Der Bereich trennt bereits auf diesem Mac installierte Images von Images, die geladen werden können.

- Wähle **Laden**, um ein verfügbares Image zu laden. Der Fortschritt wird an derselben Stelle angezeigt und kann abgebrochen werden.
- Verwende die Löschtaste neben einem installierten Image, um es nach einer Bestätigung zu entfernen.
- LocationSimulator wählt automatisch ein kompatibles installiertes Image aus, wenn du ein physisches Gerät auswählst.

<figure class="help-figure">
<img src="images/diskimages_preferences.png" alt="Einstellungen für Entwickler-Images mit den Bereichen Installiert und Verfügbar">
<figcaption>Die Verfügbarkeit im Katalog kann sich je nach Betriebssystem und Image-Generation unterscheiden.</figcaption>
</figure>

LocationSimulator aktualisiert den Katalog regelmäßig und behält eine gültige zwischengespeicherte Kopie für die Offlineverwendung. Wenn ein benötigtes Image nicht aufgeführt ist, verwende **Image manuell hinzufügen …**.

## Image manuell importieren

Wähle **Image manuell hinzufügen …**, das Betriebssystem und die Image-Generation und gib anschließend alle erforderlichen Dateien an:

- Ein **klassisches** Image benötigt `DeveloperDiskImage.dmg`, die zugehörige `.signature`-Datei und die passende Betriebssystemversion.
- Ein **personalisiertes** Image benötigt `Image.dmg`, `Image.dmg.trustcache` und `BuildManifest.plist`.

<figure class="help-figure">
<img src="images/add_diskimages.png" alt="Dialog zum manuellen Hinzufügen mit klassischen und personalisierten Image-Optionen">
<figcaption>LocationSimulator prüft die Auswahl, bevor die Importaktion aktiviert wird.</figcaption>
</figure>

Verwende Image-Dateien aus einer vertrauenswürdigen Quelle und bewahre jeden Dateisatz zusammen auf. Dateien einer anderen Betriebssystemgeneration können nicht eingebunden werden.

## Beschädigtes oder veraltetes Image ersetzen

Lösche das installierte Image, lade es erneut mit **Laden** und wähle das physische Gerät erneut aus. Wenn das Einbinden weiterhin fehlschlägt, prüfe Kopplung und Entwicklermodus in der **Geräteeinrichtung** und wähle anschließend im Fehlerdialog **Aktualisieren und erneut versuchen**.

Den vollständigen Geräteablauf findest du unter [Physisches Gerät vorbereiten](../order-1-get-started/topic-2-developerdiskimage.html).
