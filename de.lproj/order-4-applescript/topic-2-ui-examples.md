---json
{
  "metadata": {
    "title": ["Beispiele für die Benutzeroberfläche"],
    "summary": ["Automatisiere mit AppleScript Fenster, Kartensteuerung, Navigation und Einstellungen von LocationSimulator."],
    "tags": ["AppleScript", "Automatisierung", "LocationSimulator", "Fenster", "Karte", "Navigation", "Einstellungen"]
  },
  "navigation": {"order": 1},
  "presentation": {"classes": ["applescript-examples"]}
}
---

## Seitenleiste umschalten und Gerät auswählen

Die `device`-Objekte in LocationSimulator entsprechen den Geräten, die derzeit in der Seitenleiste angezeigt werden.

``` applescript
tell application "LocationSimulator"
    -- Das erste geöffnete LocationSimulator-Fenster verwenden.
    set win to first window

    -- Den Zustand der Seitenleiste umkehren: öffnen, wenn sie geschlossen ist, und umgekehrt.
    set sidebar is collapsed of win to not (sidebar is collapsed of win)

    -- Nicht nach dem ersten Gerät fragen, wenn die Liste leer ist.
    if (count devices) > 0 then
        set selected device of win to first device
    else
        clear device selection win
    end if
end tell
```

## Sichtbare Bewegungssteuerung bedienen

Die Geschwindigkeit in einem LocationSimulator-Fenster wird in Kilometern pro Stunde angegeben. Diese Zuweisungen verwenden dieselben Steuerungspfade wie die sichtbaren Bewegungssteuerungen.

``` applescript
tell application "LocationSimulator"
    -- Das erste geöffnete LocationSimulator-Fenster verwenden.
    set win to first window

    -- Radfahren auswählen und die sichtbare Geschwindigkeit auf 18 km/h setzen.
    set movement type of win to cycle
    set speed of win to 18

    -- Die folgenden Befehle bedienen die in diesem Fenster angezeigte Karte.
    tell map view of win
        -- Nach Osten ausrichten und den simulierten Standort einen Schritt vorwärts bewegen.
        set heading to 90
        step movement

        -- Die Karte auf den simulierten Standort fokussieren und anschließend hineinzoomen.
        focus simulated location
        zoom map by 0.5
    end tell
end tell
```

## Versetzen oder eine Kartenaktion auswählen

`relocate` versetzt sofort, ohne UI anzuzeigen. `request relocate` zeigt dieselben Aktionen zum Teleportieren oder Navigieren wie ein langer Druck auf die Karte an; die Auswahl „Standort festlegen“ berücksichtigt anschließend die Bestätigungseinstellung.

``` applescript
tell application "LocationSimulator"
    tell map view of first window
        -- Koordinaten verwenden die Reihenfolge {Breitengrad, Längengrad}.
        request relocate to {37.3305976, -122.0265794}

        -- Den simulierten Standort zwei Sekunden aktiv lassen.
        delay 2

        -- Die Standortsimulation beenden und zum echten Gerätestandort zurückkehren.
        reset simulation
    end tell
end tell
```

## Das ausgewählte Gerät in LocationSpoofer zuordnen

LocationSimulator stellt eine schreibgeschützte Beschreibung des Geräts bereit, das auf einer Karte dargestellt wird. AppleScript-Objektreferenzen bleiben Eigentum der Anwendung, die sie zurückgegeben hat. Verwende daher die artpräfixierte `id` des Geräts, um dasselbe logische Gerät in LocationSpoofer aufzulösen. Ordne nicht nur über die `udid` zu: Ein physisches Gerät und ein Simulator können dieselbe UDID haben.

Dieses Beispiel berechnet außerdem eine Route in LocationSpoofer und übergibt die resultierende Koordinatenliste an die Navigationsaktion der sichtbaren Karte.

``` applescript
tell application "LocationSimulator"
    -- Die sichtbare Karte, die ID ihres ausgewählten Geräts und die simulierte Startkoordinate merken.
    set win to first window
    set myMap to map view of win

    tell myMap
        set selectedDeviceID to id of selected device
        set startCoordinate to anchor location

        -- Die automatische Umkehr ist in LocationSimulator eine sichtbare Kartensteuerung.
        set navigate back automatically to false
    end tell
end tell

tell application "LocationSpoofer"
    -- Über die gemeinsame ID eine LocationSpoofer-eigene Gerätereferenz auflösen.
    if not (exists device id selectedDeviceID) then
        error "Das in LocationSimulator ausgewählte Gerät ist in LocationSpoofer nicht verfügbar."
    end if
    set myDevice to device id selectedDeviceID

    if not (supports location simulation of myDevice) then
        error "Das ausgewählte Gerät unterstützt keine Standortsimulation."
    end if
    set mySimulation to location simulation of myDevice

    -- Gerätespezifische Optionen konfigurieren, die LocationSimulator nicht bereitstellt.
    set movement speed variance mySimulation variance range {0.9, 1.1}
    configure GPS uncertainty mySimulation offset range {1.0, 4.0} ¬
        interval range {0.5, 2.0}

    -- LocationSpoofer auffordern, eine Fußgängerroute zu berechnen.
    -- Das Zeichen ¬ setzt diesen Befehl in der nächsten Zeile fort.
    set routeCoordinates to calculate route from startCoordinate ¬
        to {37.3345976, -122.0265794} movement type walk

end tell

tell application "LocationSimulator"
    tell myMap
        -- Die berechnete Route anzeigen und auf der sichtbaren Karte verfolgen.
        start navigation route routeCoordinates
    end tell
end tell
```

## Angezeigten Simulationsstatus lesen

Die Kartenwerte in LocationSimulator sind schreibgeschützt. Sie beschreiben den derzeit in der Benutzeroberfläche angezeigten Status und eignen sich zur Abfrage asynchroner Vorgänge.

``` applescript
tell application "LocationSimulator"
    tell map view of first window
        -- Zusammengehörige Werte in Listen gruppieren, damit sie leichter geprüft werden können.
        set movementState to {movement trajectory, playback state, GPS uncertainty enabled}
        set locations to {reported location, anchor location}
        set routeState to {route coordinate index, route coordinate count, route progress}

        -- Das Zeichen ¬ setzt diesen Befehl in der nächsten Zeile fort.
        set runtimeState to {scheduled activity, location change in progress, ¬
            can play movement, can step movement, last event id, shows user alert}

        -- Alle vier Listen im Ergebnisbereich des Skripteditors anzeigen.
        return {movementState, locations, routeState, runtimeState}
    end tell
end tell
```

## Angezeigte zurückgelegte Strecke zurücksetzen

Das Zurücksetzen des Zählers ändert weder den simulierten Standort noch Route, Wiedergabestatus, Richtung oder Geschwindigkeit.

``` applescript
tell application "LocationSimulator"
    reset traveled distance (map view of first window)
end tell
```

## Globale Einstellungen ändern

Globale Einstellungen für Bewegungsvariation und GPS-Ungenauigkeit haben bewusst Vorrang. Ihre Anwendung kann gerätespezifische Werte überschreiben, die zuvor über LocationSpoofer konfiguriert wurden.

``` applescript
tell application "LocationSimulator"
    -- Die Farben der App an die aktuelle macOS-Darstellung anpassen.
    set appearance to system appearance

    -- Vor dem Ändern eines Gerätestandorts eine Bestätigung anfordern.
    set confirm teleportation to true

    -- Natürlichere Bewegung und GPS-Variation aktivieren.
    set vary movement speed to true
    set simulate GPS uncertainty to true
    set movement control behavior to natural controls
    set movement speed unit to kilometres per hour

    -- Bei der Auswahl eines Suchergebnisses die Karte fokussieren und den Hybridstil verwenden.
    set search result behavior to focus map
    set default map type to hybrid
end tell
```
