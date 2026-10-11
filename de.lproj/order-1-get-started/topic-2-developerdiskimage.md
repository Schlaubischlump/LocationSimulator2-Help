---json
{
  "metadata": {
    "title": ["Physisches Gerät vorbereiten"],
    "summary": ["Kopple ein physisches Gerät, aktiviere den Entwicklermodus und binde das passende Entwickler-Image ein."],
    "tags": ["physisches Gerät", "koppeln", "Entwicklermodus", "Entwickler-Image", "einbinden", "laden"]
  },
  "navigation": {"order": 1}
}
---

Bevor LocationSimulator Standorte an ein physisches Gerät senden kann, muss das Gerät gekoppelt sein. Falls erforderlich, müssen außerdem der Entwicklermodus aktiviert und ein kompatibles Entwickler-Image eingebunden werden.

## Automatische Vorbereitung

Wähle das physische Gerät in der Seitenleiste aus. LocationSimulator prüft die Geräteinformationen, verfügbaren Dienste und den aktuellen Installationsstatus. Ist auf dem Gerät bereits ein Entwickler-Image vorhanden, verwendet die App dieses weiter. Andernfalls nutzt sie zwischengespeicherte Dateien oder lädt ein passendes Paket. Während eines Downloads ersetzt eine kreisförmige Fortschrittsanzeige das Gerätesymbol. Während der Personalisierung und Installation zeigt die Seitenleiste einen Aktivitätsindikator. Kartenbefehle bleiben bis zum erfolgreichen Abschluss deaktiviert.

<figure class="help-figure">
<img src="images/download_devdiskimage.png" alt="Downloadfortschritt eines Entwickler-Images neben einem ausgewählten physischen Gerät">
<figcaption>Nach Abschluss der Vorbereitung kann das ausgewählte Gerät verwendet werden.</figcaption>
</figure>

LocationSimulator wählt das vom Gerät benötigte Image-Format:

- **Klassische Images** verwenden `DeveloperDiskImage.dmg` und `DeveloperDiskImage.dmg.signature`.
- **Personalisierte Images** verwenden `Image.dmg`, `Image.dmg.trustcache` und `BuildManifest.plist`.
- **Cryptex-Images** benötigen zusätzlich `Image.dmg.cryptex_info` und `Image.dmg.root_hash`.

Vor iOS 17 verwendet die App klassische Images. iOS 17–26 verwendet personalisierte Images. Ab iOS 27 bevorzugt die App Cryptex, wenn das Gerät den Dienst bereitstellt; andernfalls verwendet sie ein personalisiertes Image. Ein bereits von Xcode oder einem anderen Werkzeug installiertes kompatibles Image kann ebenfalls weiterverwendet werden.

Normalerweise musst du nicht zwischen diesen Formaten wählen. Öffne die [Einstellungen für Entwickler-Images](../order-3-preferences/topic-3-developer-images.html) nur, wenn kein automatischer Download verfügbar ist oder du ein beschädigtes Image ersetzen musst.

## Manuelle Geräteeinrichtung

LocationSimulator führt normalerweise alle Einrichtungsschritte automatisch aus oder fordert dich zu erforderlichen Aktionen auf, beispielsweise zur Eingabe deines Passworts. Wenn die automatische Einrichtung nicht funktioniert, öffne über die Informationstaste neben einem physischen Gerät die **Geräteeinrichtung**. Abhängig vom Gerät bietet sie folgende Aktionen:

- Das Gerät koppeln oder einen Kopplungsdatensatz wiederherstellen.
- Die Option für den Entwicklermodus in den Einstellungen sichtbar machen.
- Den Entwicklermodus aktivieren und das Gerät neu starten.
- Nach dem Neustart die erforderliche Bestätigung anfordern.

<figure class="help-figure">
<img src="images/device_setup.png" alt="Geräteeinrichtung mit Aktionen zum Koppeln und für den Entwicklermodus">
<figcaption>Führe nur die Aktionen aus, die für das ausgewählte Gerät als erforderlich angezeigt werden.</figcaption>
</figure>

Der Entwicklermodus ist ab iOS 16 erforderlich. Lass das Gerät entsperrt und bestätige während der Einrichtung die Hinweise auf dem Gerät.

## Wenn ein Image nicht eingebunden werden kann

Wähle im Fehlerdialog **Aktualisieren und erneut versuchen**. LocationSimulator lädt und prüft neue kompatible Dateien. Anschließend entfernt die App das aktive Entwickler-Image vom Gerät und installiert das neue Paket. Schlägt der Download fehl, bleibt das aktive Image auf dem Gerät erhalten.

<figure class="help-figure">
<img src="images/developer_image_error.png" alt="Fehlerdialog für ein Entwickler-Image mit Aktualisieren und erneut versuchen">
<figcaption>Eine veraltete Verbindung, eine unterbrochene Übertragung oder ein inkompatibles Image kann das Einbinden verhindern.</figcaption>
</figure>

Wenn der neue Versuch ebenfalls fehlschlägt:

1. Lass das Gerät über USB verbunden und entsperrt.
2. Öffne die **Geräteeinrichtung** und prüfe Kopplung und Entwicklermodus.
3. Öffne **Einstellungen › Entwickler-Images**, entferne das möglicherweise fehlerhafte installierte Image und lade es erneut.
4. Wähle das Gerät erneut aus.

> **Hinweis:** Nach einem Neustart oder Betriebssystemupdate muss das Entwickler-Image möglicherweise erneut eingebunden werden. LocationSimulator erledigt dies bei der nächsten Auswahl des Geräts.
