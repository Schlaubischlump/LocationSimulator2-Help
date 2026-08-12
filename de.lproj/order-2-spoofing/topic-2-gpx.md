---json
{
  "metadata": {
    "title": ["Einer GPX-Datei folgen"],
    "summary": ["Öffne eine GPX-Datei und spiele ausgewählte Tracks, Routen oder Wegpunkte als simulierte Route ab."],
    "tags": ["GPX", "Track", "Route", "Wegpunkt", "Datei", "Wiedergabe", "Navigation"]
  },
  "navigation": {"order": 1}
}
---

Lade Tracks, Routen oder Wegpunkte aus einer GPX-Datei und spiele die ausgewählten Koordinaten als LocationSimulator-Route ab.

## GPX-Inhalt öffnen und auswählen

Wähle **Ablage › GPX-Datei öffnen …** oder verwende die GPX-Aktion in der Symbolleiste. Eine Datei mit genau einem verwendbaren Element wird automatisch ausgewählt. Sind mehrere Tracks, Segmente, Routen oder Wegpunkte vorhanden, zeigt **GPX-Inhalt auswählen** diese in einer hierarchischen Liste an.

Du kannst einen vollständigen Track, einzelne Segmente oder mehrere Elemente auswählen. Mehrere ausgewählte Elemente werden in der Reihenfolge der Datei zusammengefügt.

<figure class="help-figure">
<img src="images/select_route.png" alt="Auswahl des GPX-Inhalts mit Tracks, Segmenten, Routen und Wegpunkten">
<figcaption>Wähle einen oder mehrere Einträge aus, um die Wiedergaberoute zu erstellen.</figcaption>
</figure>

## Start der Wiedergabe wählen

Enthält die Auswahl mehr als eine Koordinate, wähle:

- **Zum Start teleportieren und folgen**, um das Gerät auf die erste GPX-Koordinate zu setzen und die Wiedergabe zu beginnen.
- **Zum Start navigieren und folgen**, um eine Verbindungsroute vom aktuellen Standort zu berechnen, die GPX-Koordinaten anzuhängen und die Wiedergabe zu beginnen.

Die zweite Option ist verfügbar, wenn bereits ein simulierter Standort vorhanden ist. Für die Verbindungsroute wird die aktuelle Bewegungsart zum Gehen, Radfahren oder Autofahren verwendet.

Eine Auswahl mit nur einer Koordinate legt den Standort fest, ohne eine Route zu erstellen.

## Route steuern

Für eine GPX-Wiedergabe verwendest du dieselben Steuerungen zum Pausieren, schrittweisen Bewegen, Fortsetzen und Abbrechen wie bei einer berechneten Route. Weitere Informationen findest du unter [Zu einem Ziel navigieren](topic-1-navigate.html).

Wenn LocationSimulator keine verwendbaren Koordinaten findet, prüfe, ob die Datei gültige GPX-Tracks, Routenpunkte oder Wegpunkte enthält.
