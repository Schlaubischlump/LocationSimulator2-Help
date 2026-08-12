---json
{
  "metadata": {
    "title": ["Standort festlegen und bewegen"],
    "summary": ["Lege eine erste simulierte Koordinate fest, bewege sie manuell oder starte eine fortlaufende Bewegung."],
    "tags": ["Standort", "teleportieren", "Bewegung", "Koordinate", "Ausrichtung", "Geschwindigkeit", "zurücksetzen"]
  },
  "navigation": {"order": 2}
}
---

Nachdem du ein bereites Gerät oder einen Simulator ausgewählt hast, legst du auf der Karte eine erste Koordinate fest und steuerst, wie sich der simulierte Standort verändert.

## Ersten Standort festlegen

Drücke ungefähr eine halbe Sekunde auf die Karte. Die Standortmarkierung erscheint an dieser Koordinate und das ausgewählte Gerät beginnt, diesen Standort zu melden.

<figure class="help-figure">
<img src="images/location_marker.png" alt="LocationSimulator-Karte mit einem aktiven simulierten Standort">
<figcaption>Die Markierung zeigt den Standort, den das ausgewählte Gerät derzeit meldet.</figcaption>
</figure>

Du kannst auch **Navigation › Koordinaten eingeben** verwenden, **Standort dieses Geräts verwenden** wählen, einen zuletzt verwendeten Standort auswählen oder die Suche nutzen. Unter **Einstellungen › Allgemein** legt **Ergebnis auswählen** fest, ob ein Suchergebnis nur auf der Karte fokussiert oder sofort als simulierter Standort angewendet wird.

## Standort festlegen oder hierher navigieren

Drücke länger auf einen anderen Punkt, nachdem ein Standort aktiv ist. Wähle:

- **Standort festlegen**, um sofort dorthin zu springen.
- **Hierher navigieren**, um eine Route vom aktuellen Standort zu berechnen.

<figure class="help-figure">
<img src="images/teleport_or_navigate.png" alt="Kartenmenü mit Standort festlegen und Hierher navigieren">
<figcaption>Wenn „Teleportieren bestätigen“ aktiviert ist, muss das Springen bestätigt werden.</figcaption>
</figure>

Mehr zum Verhalten von Routen erfährst du unter [Zu einem Ziel navigieren](../order-2-spoofing/topic-1-navigate.html).

## Manuell oder fortlaufend bewegen

Der Richtungsring und die mittlere Bewegungstaste steuern richtungsbasierte Bewegungen:

- Ziehe oder klicke auf den äußeren Ring, um eine Ausrichtung festzulegen.
- Klicke im pausierten Zustand auf die mittlere Taste, um einen Schritt auszuführen.
- Drücke länger auf die mittlere Taste oder drücke die Leertaste, um eine fortlaufende Bewegung zu starten.
- Klicke auf die hervorgehobene mittlere Taste oder drücke erneut die Leertaste, um zu pausieren, ohne die Ausrichtung zu verlieren.

Wähle unter **Navigation › Bewegungsart** Gehen, Radfahren oder Autofahrt und passe die Wiedergabe mit **Bewegungsgeschwindigkeit** an.

<div class="image-pair">
<figure class="help-figure">
<img src="images/move.png" alt="Pausierte Bewegungssteuerung mit ausgewählter Ausrichtung">
<figcaption>Pausierte Bewegung</figcaption>
</figure>
<figure class="help-figure">
<img src="images/automove.png" alt="Hervorgehobene Bewegungssteuerung während der fortlaufenden Wiedergabe">
<figcaption>Fortlaufende Wiedergabe</figcaption>
</figure>
</div>

Das Verhalten der Pfeiltasten kannst du unter **Einstellungen › Bewegung** ändern. **Natürlich** ordnet die Pfeile vor dem Schritt den Himmelsrichtungen zu. **Traditionell** bewegt mit Auf und Ab entlang der Ausrichtung und dreht sie mit Links und Rechts.

**GPS-Ungenauigkeit simulieren** variiert die gemeldete Koordinate um den stabilen Bewegungsstandort. Dadurch wird weder eine Route fortgesetzt noch die zurückgelegte Strecke erhöht.

## Simulation beenden

Wähle **Navigation › Standort zurücksetzen** oder verwende die Zurücksetzen-Taste in der Symbolleiste. Bestätige das Zurücksetzen, um den simulierten Standort zu entfernen und wieder die normalen Ortungsdienste des Geräts zu verwenden.

<figure class="help-figure">
<img src="images/reset.png" alt="Bestätigung zum Zurücksetzen des Standorts in LocationSimulator">
<figcaption>Beim Zurücksetzen werden die aktuelle Route und die simulierte Koordinate entfernt.</figcaption>
</figure>

Wenn ein Standortbefehl fehlschlägt, prüfe, ob LocationSpoofer noch verbunden und die Vorbereitung des physischen Geräts abgeschlossen ist. Durch erneutes Auswählen wird der Gerätestatus aktualisiert. Wiederholte Fehler mit physischen Geräten lassen sich meist am besten über die **Geräteeinrichtung** untersuchen.
