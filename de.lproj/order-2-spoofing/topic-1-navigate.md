---json
{
  "metadata": {
    "title": ["Zu einem Ziel navigieren"],
    "summary": ["Berechne und spiele eine realistische Route zum Gehen, Radfahren oder Autofahren zu einem Kartenziel ab."],
    "tags": ["Navigation", "Route", "Ziel", "Gehen", "Radfahren", "Autofahrt", "Wiedergabe"]
  },
  "navigation": {"order": 0}
}
---

Erstelle eine realistische Route vom aktuellen simulierten Standort zu einem anderen Punkt auf der Karte und spiele sie mit einer Geschwindigkeit zum Gehen, Radfahren oder Autofahren ab.

## Route berechnen

Lege einen ersten Standort fest, wähle **Navigation › Bewegungsart** und drücke länger auf das Ziel auf der Karte. Wähle **Hierher navigieren**, um die Route zu berechnen und zu übernehmen. Die Wiedergabe beginnt, sobald die Route bereit ist.

<figure class="help-figure">
<img src="images/navigate.png" alt="LocationSimulator mit einer aktiven Route und Bewegungssteuerungen">
<figcaption>Die Routendarstellung unterscheidet zwischen dem abgeschlossenen und dem verbleibenden Teil der Strecke.</figcaption>
</figure>

## Pausieren, schrittweise bewegen und fortsetzen

Drücke die Leertaste oder klicke auf die hervorgehobene Bewegungstaste, um zu pausieren, ohne die Route zu verwerfen. Klicke während der Pause auf die Bewegungstaste oder drücke Auf, um eine Routenkoordinate weiterzugehen. Drücke die Leertaste oder länger auf die Bewegungstaste, um die fortlaufende Wiedergabe fortzusetzen.

Die Route gibt ihre Richtung selbst vor. Deshalb ist der Richtungsring während der Routennavigation nicht verfügbar. Bewegungsgeschwindigkeit und optionale Geschwindigkeitsvariation gelten weiterhin.

> **Wichtig:** Ein kurzer Klick pausiert eine aktive Route. Wenn du während der Wiedergabe länger auf die Bewegungstaste drückst, wird die Route abgebrochen und die pausierte richtungsbasierte Bewegung wiederhergestellt.

## Ohne Zurücksetzen abbrechen

Wähle **Navigation › Navigation abbrechen**, um die Route zu verwerfen und die aktuelle simulierte Koordinate beizubehalten. Die Bewegungssteuerung kehrt pausiert in den Richtungsmodus zurück.

**Standort zurücksetzen** verhält sich anders: Dabei werden sowohl die Route als auch die simulierte Koordinate entfernt.

## Eine Route wiederholen

Klicke auf die Schaltfläche zur Routenwiederholung, um zwischen **Aus**, **Schleife** und **Automatisch umkehren** zu wechseln. Du kannst den Modus auch unter **Navigation › Routenwiederholung** auswählen. Schleife und Automatisch umkehren heben die Schaltfläche hervor.

- **Aus** beendet die Navigation am Ziel.
- **Schleife** springt zum Anfang zurück und folgt der Route erneut. Der Sprung zählt nicht zur zurückgelegten Strecke.
- **Automatisch umkehren** folgt der Route vom Ziel zurück und kehrt an jedem Endpunkt erneut um.

Pausierte Navigation bleibt bei der Wiederholung pausiert; laufende Wiedergabe läuft weiter. Leere Routen und Routen ohne Bewegung werden beendet.
