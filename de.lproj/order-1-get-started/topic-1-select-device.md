---json
{
  "metadata": {
    "title": ["Gerät verbinden und auswählen"],
    "summary": ["Verbinde dich mit LocationSpoofer und wähle ein physisches iOS-Gerät oder einen laufenden Xcode-Simulator aus."],
    "tags": ["verbinden", "LocationSpoofer", "Gerät", "iOS", "Simulator", "koppeln", "USB", "WLAN"]
  },
  "navigation": {"order": 0}
}
---

LocationSimulator kommuniziert über die auf einem Mac laufende LocationSpoofer-Hilfsapp mit physischen Geräten und dem Xcode-Simulator.

## Mit LocationSpoofer verbinden

Starte LocationSpoofer, bevor du LocationSimulator öffnest. Eine Hilfsapp auf demselben Mac wird automatisch verbunden. Wenn Hilfsapps in der Nähe gefunden werden, wähle eine aus und tippe auf **Fortfahren**. Bei der ersten Verbindung kann der sechsstellige Kopplungscode aus LocationSpoofer abgefragt werden.

> **Tipp:** Lass LocationSpoofer geöffnet, während du die App verwendest. Wenn die Suche länger als erwartet dauert, prüfe, ob sich beide Apps auf demselben Mac oder im selben lokalen Netzwerk befinden.

## In der Seitenleiste auswählen

Die Seitenleiste teilt verfügbare Ziele in zwei Gruppen auf:

- **iOS-Geräte** enthält verbundene physische Geräte. Der Untertitel zeigt das Betriebssystem und eine Verbindung über USB oder WLAN an.
- **Simulatoren** enthält laufende Instanzen des Xcode-Simulators.

<figure class="help-figure">
<img src="images/no_device.png" alt="LocationSimulator-Seitenleiste mit physischen Geräten und laufenden Simulatoren">
<figcaption>Wähle ein Gerät oder einen Simulator aus, um dessen Karte zu öffnen.</figcaption>
</figure>

USB wird bevorzugt, wenn dasselbe physische Gerät zusätzlich über WLAN verfügbar ist. Für eine WLAN-Verbindung muss bereits ein Kopplungsdatensatz vorhanden sein; kopple das Gerät zuerst über USB.

## Nach der Auswahl

Ein Simulator ist einsatzbereit, sobald seine Karte erscheint. Ein physisches Gerät muss möglicherweise noch gekoppelt, für den Entwicklermodus vorbereitet oder mit einem kompatiblen Entwickler-Image verbunden werden. LocationSimulator führt diese Schritte automatisch aus und deaktiviert Gerätebefehle vorübergehend.

Öffne über die Informationstaste neben einem physischen Gerät die **Geräteeinrichtung**. Dort kannst du das Gerät koppeln, eine Kopplung wiederherstellen und die Schritte für den Entwicklermodus abschließen. Lies unter [Physisches Gerät vorbereiten](topic-2-developerdiskimage.html) weiter, wenn die Karte nicht verfügbar bleibt.

Wenn die Seitenleiste leer ist, verbinde und entsperre ein physisches Gerät, bestätige dessen Vertrauensabfrage oder starte einen Xcode-Simulator.
