---json
{
  "metadata": {
    "title": ["Nützliche Handler"],
    "summary": ["Wiederverwendbare AppleScript-Handler für LocationSimulator-UI-Aktionen, Navigation, GPX-Verarbeitung und schrittweises Versetzen."],
    "tags": ["AppleScript", "Handler", "Funktionen", "LocationSimulator", "LocationSpoofer", "GPX", "Interpolation", "Navigation"]
  },
  "navigation": {"order": 3},
  "presentation": {"classes": ["applescript-examples"]}
}
---

Handler sind Funktionen, die in dem Skript definiert werden, das die Apps aufruft. Sie sind keine zusätzlichen Befehle in einem der App-Wörterbücher. Kopiere die benötigten Handler in dein Skript. Wenn du einen Handler innerhalb eines `tell application`-Blocks aufrufst, stelle seinem Namen `my` voran, damit AppleScript den Aufruf an dein Skript statt an die App sendet.

Aktionen für sichtbare Fenster verwenden LocationSimulator; direkte Gerätesteuerung, Koordinatenberechnungen und GPX-Verarbeitung verwenden LocationSpoofer.

## Sichtbare UI-Aktionen wiederverwenden

Diese Handler bedienen das erste LocationSimulator-Fenster. `firstMap` wählt bei Bedarf das erste verfügbare Gerät aus; `waitForMap` wartet, bis die Vorbereitung eines physischen Geräts abgeschlossen ist, bevor die sichtbare Karte zurückgegeben wird.

`moveLocation` akzeptiert `"up"`, `"right"`, `"down"` oder `"left"`. Übergib `missing value`, um die aktuelle Ausrichtung beizubehalten. `toggleAutoMove` verwendet die semantischen Wiedergabebefehle.

``` applescript
on selectFirstDevice()
    tell application "LocationSimulator"
        if (count windows) is 0 then error "Öffne zuerst ein LocationSimulator-Fenster."
        if (count devices) is 0 then error "Es ist kein Gerät verfügbar."
        set selected device of first window to first device
        return selected device of first window
    end tell
end selectFirstDevice

on waitForMap(timeoutSeconds)
    set deadline to (current date) + timeoutSeconds
    repeat
        tell application "LocationSimulator"
            if (count windows) is 0 then error "Öffne zuerst ein LocationSimulator-Fenster."
            set targetMap to map view of first window
        end tell
        if targetMap is not missing value then return targetMap
        if (current date) > deadline then ¬
            error "Zeitüberschreitung beim Warten auf die Karte des ausgewählten Geräts."
        delay 0.1
    end repeat
end waitForMap

on firstMap()
    tell application "LocationSimulator"
        if (count windows) is 0 then error "Öffne zuerst ein LocationSimulator-Fenster."
        if (selected device of first window) is missing value then my selectFirstDevice()
    end tell
    return my waitForMap(60)
end firstMap

on toggleSidebar()
    tell application "LocationSimulator"
        if (count windows) is 0 then error "Öffne zuerst ein LocationSimulator-Fenster."
        tell first window
            set sidebar is collapsed to not (sidebar is collapsed)
            return sidebar is collapsed
        end tell
    end tell
end toggleSidebar

on setDefaultLocation()
    tell application "LocationSimulator"
        relocate my firstMap() to {37.3305976, -122.0265794}
    end tell
end setDefaultLocation

on rotateHeading(byDegrees)
    tell application "LocationSimulator"
        set targetMap to my firstMap()
        set newHeading to ((heading of targetMap) + byDegrees) mod 360
        if newHeading < 0 then set newHeading to newHeading + 360
        set heading of targetMap to newHeading
        return newHeading
    end tell
end rotateHeading

on resetLocation()
    tell application "LocationSimulator" to reset simulation my firstMap()
end resetLocation

on moveLocation(directionName)
    tell application "LocationSimulator"
        set targetMap to my firstMap()
        if directionName is "up" then
            set heading of targetMap to 0
        else if directionName is "right" then
            set heading of targetMap to 90
        else if directionName is "down" then
            set heading of targetMap to 180
        else if directionName is "left" then
            set heading of targetMap to 270
        else if directionName is not missing value then
            error "Die Richtung muss up, right, down, left oder missing value sein."
        end if
        step movement targetMap
    end tell
end moveLocation

on toggleAutoMove()
    tell application "LocationSimulator"
        set targetMap to my firstMap()
        if playback state of targetMap is playback playing then
            pause movement targetMap
            return false
        else
            play movement targetMap
            return true
        end if
    end tell
end toggleAutoMove

on cycleRouteRepeatMode()
    tell application "LocationSimulator"
        set targetMap to my firstMap()
        set currentMode to route repeat mode of targetMap
        if currentMode is off then
            set route repeat mode of targetMap to loop
        else if currentMode is loop then
            set route repeat mode of targetMap to autoreverse
        else
            set route repeat mode of targetMap to off
        end if
        return route repeat mode of targetMap
    end tell
end cycleRouteRepeatMode

on toggleAutoFocus()
    tell application "LocationSimulator"
        set targetMap to my firstMap()
        set focus automatically of targetMap to not (focus automatically of targetMap)
        return focus automatically of targetMap
    end tell
end toggleAutoFocus

on run
    selectFirstDevice()
    setDefaultLocation()
    delay 1
    moveLocation("right")
    rotateHeading(15)
    toggleAutoFocus()
end run
```

`setDefaultLocation` verwendet `relocate` für eine sofortige Änderung ohne UI. Der Handler zum Zurücksetzen folgt dem sichtbaren UI-Pfad, berücksichtigt die Bestätigungseinstellung von LocationSimulator und kann einen Hinweis anzeigen.

## Navigation und Bestätigungen wiederverwenden

`navigateTo` ordnet das in der UI ausgewählte Gerät über seine artpräfixierte `id` dem LocationSpoofer-Gerät zu, berechnet eine Route mit dem im Fenster gewählten Bewegungstyp und startet sie auf der sichtbaren Karte. `requestLocationChange` zeigt die normale Auswahl von LocationSimulator zum Versetzen an und wartet, bis das daraus resultierende Teleportieren oder Navigieren abgeschlossen ist.

Beide Handler deaktivieren die Routenwiederholung vorübergehend, damit ihre Warteschleifen enden können, und stellen anschließend die vorherige Einstellung wieder her.

``` applescript
on waitForMap(timeoutSeconds)
    set deadline to (current date) + timeoutSeconds
    repeat
        tell application "LocationSimulator"
            if (count windows) is 0 then error "Öffne zuerst ein LocationSimulator-Fenster."
            set targetMap to map view of first window
        end tell
        if targetMap is not missing value then return targetMap
        if (current date) > deadline then ¬
            error "Zeitüberschreitung beim Warten auf die Karte des ausgewählten Geräts."
        delay 0.1
    end repeat
end waitForMap

on firstMap()
    tell application "LocationSimulator"
        if (count windows) is 0 then error "Öffne zuerst ein LocationSimulator-Fenster."
        if (selected device of first window) is missing value then error "Wähle zuerst ein Gerät aus."
    end tell
    return my waitForMap(60)
end firstMap

on waitForLocationChange(targetMap, startingEventID)
    set deadline to (current date) + 60
    set alertWasVisible to false
    set alertClosedAt to missing value
    repeat
        tell application "LocationSimulator"
            set alertIsVisible to shows user alert of targetMap
            set changeIsRunning to location change in progress of targetMap
            set currentEventID to last event id of targetMap
            set currentSchedule to scheduled activity of targetMap
            -- Werte die App-Aufzählung aus, solange ihre Terminologie verfügbar ist.
            set scheduleIsSuspended to currentSchedule is schedule suspended
        end tell

        if alertIsVisible then
            set alertWasVisible to true
            set alertClosedAt to missing value
        else
            if currentEventID is not startingEventID and not changeIsRunning then return
            if scheduleIsSuspended then ¬
                error "Standortaktualisierungen wurden nach einem Gerätefehler angehalten."
            if alertWasVisible and alertClosedAt is missing value then ¬
                set alertClosedAt to current date
            -- Ein geschlossenes Fenster ohne Ereignis bedeutet nach kurzer Frist Abbrechen.
            if alertClosedAt is not missing value and ¬
                ((current date) - alertClosedAt) > 1 and ¬
                currentEventID is startingEventID and not changeIsRunning then return
        end if
        if (current date) > deadline then ¬
            error "Zeitüberschreitung beim Warten auf die Standortänderung."
        delay 0.1
    end repeat
end waitForLocationChange

on navigateTo(destination)
    tell application "LocationSimulator"
        set targetMap to my firstMap()
        set startCoordinate to reported location of targetMap
        if startCoordinate is missing value then ¬
            error "Lege zuerst einen simulierten Startort fest."
        set selectedDeviceID to id of selected device of targetMap
        set movementProfile to movement type of first window
        set previousRepeatMode to route repeat mode of targetMap
        set startingEventID to last event id of targetMap
        set route repeat mode of targetMap to off
        set focus automatically of targetMap to true
    end tell

    try
        tell application "LocationSpoofer"
            if not (exists device id selectedDeviceID) then ¬
                error "Das ausgewählte Gerät ist in LocationSpoofer nicht verfügbar."
            set routeCoordinates to calculate route from startCoordinate ¬
                to destination movement type movementProfile
        end tell

        tell application "LocationSimulator"
            start navigation targetMap route routeCoordinates
        end tell
        my waitForLocationChange(targetMap, startingEventID)
    on error errorMessage number errorNumber
        tell application "LocationSimulator" to ¬
            set route repeat mode of targetMap to previousRepeatMode
        error errorMessage number errorNumber
    end try

    tell application "LocationSimulator" to ¬
        set route repeat mode of targetMap to previousRepeatMode
    return routeCoordinates
end navigateTo

on requestLocationChange(destination)
    tell application "LocationSimulator"
        set targetMap to my firstMap()
        set previousRepeatMode to route repeat mode of targetMap
        set startingEventID to last event id of targetMap
        set route repeat mode of targetMap to off
        tell targetMap to request relocate to destination
    end tell

    try
        my waitForLocationChange(targetMap, startingEventID)
    on error errorMessage number errorNumber
        tell application "LocationSimulator" to ¬
            set route repeat mode of targetMap to previousRepeatMode
        error errorMessage number errorNumber
    end try

    tell application "LocationSimulator" to ¬
        set route repeat mode of targetMap to previousRepeatMode
end requestLocationChange

on run
    -- Fragen, ob zu dieser Koordinate teleportiert oder navigiert werden soll.
    requestLocationChange({37.3345976, -122.0265794})

    -- Oder ohne diese Auswahl eine Route berechnen und ihr folgen.
    -- navigateTo({37.3345976, -122.0265794})
end run
```

## Koordinaten- und GPX-Helfer wiederverwenden

`headingBetween` berechnet die anfängliche Kompassrichtung von einer Koordinate zu einer anderen. `coordinateFrom` gibt eine ungefähre Koordinate zurück, die eine bestimmte Anzahl Meter entlang einer Richtung liegt. `coordinatesFromGPX` fasst alle Wegpunkte, Routenpunkte und Trackpunkte in Dokumentreihenfolge zusammen.

`updateLocationWithInterpolation` führt ein schrittweises Versetzen entlang einer geraden Linie aus. Seine Schrittlänge wird in Metern und seine Pause in Sekunden angegeben. `playGPX` wendet diesen Handler auf jede Koordinate einer GPX-Datei an und schließt das geladene Dokument immer. Dadurch entstehen ausdrückliche Versetzungen entlang gerader Linien. Verwende für normale Routen bevorzugt den eingebauten Befehl `start navigation`; dieser verwaltet Interpolation, Pause/Wiedergabe, Geschwindigkeit und Fortschritt selbst.

``` applescript
on headingBetween(startCoordinate, endCoordinate)
    set latitude1 to (first item of startCoordinate) * pi / 180
    set longitude1 to (second item of startCoordinate) * pi / 180
    set latitude2 to (first item of endCoordinate) * pi / 180
    set longitude2 to (second item of endCoordinate) * pi / 180
    set longitudeDelta to longitude2 - longitude1

    tell application "LocationSpoofer"
        set yValue to (sin of longitudeDelta) * (cos of latitude2)
        set xValue to (cos of latitude1) * (sin of latitude2) - ¬
            (sin of latitude1) * (cos of latitude2) * (cos of longitudeDelta)
        set headingDegrees to (atan2 y yValue x xValue) * 180 / pi
    end tell

    set headingDegrees to headingDegrees mod 360
    if headingDegrees < 0 then set headingDegrees to headingDegrees + 360
    return headingDegrees
end headingBetween

on coordinateFrom(startCoordinate, bearingDegrees, distanceMetres)
    set earthRadius to 6.371E+6
    set earthCircle to 2 * pi * earthRadius
    set bearingRadians to bearingDegrees * pi / 180

    tell application "LocationSpoofer"
        set northDistance to distanceMetres * (cos of bearingRadians)
        set eastDistance to distanceMetres * (sin of bearingRadians)
        set newLatitude to (first item of startCoordinate) + ¬
            northDistance * 360 / earthCircle
        set longitudeCircle to earthCircle * (cos of (newLatitude * pi / 180))
    end tell

    if longitudeCircle is 0 then error "An den Polen ist ein Längengradschritt nicht definiert."
    set newLongitude to (second item of startCoordinate) + ¬
        eastDistance * 360 / longitudeCircle
    -- Das Ergebnis muss im von Core Location akzeptierten Bereich bleiben.
    -- AppleScript behält negative Reste; normalisiere am Datumswechsel zweimal.
    set newLongitude to ((((newLongitude + 180) mod 360) + 360) mod 360) - 180
    return {newLatitude, newLongitude}
end coordinateFrom

on coordinatesFromGPX(gpxDocument)
    set allCoordinates to {}
    tell application "LocationSpoofer"
        repeat with waypointItem in every waypoint of gpxDocument
            set end of allCoordinates to get coordinate of waypointItem
        end repeat
        repeat with routeItem in every route of gpxDocument
            repeat with pointItem in every route point of routeItem
                set end of allCoordinates to get coordinate of pointItem
            end repeat
        end repeat
        repeat with trackItem in every track of gpxDocument
            repeat with segmentItem in every segment of trackItem
                repeat with pointItem in every track point of segmentItem
                    set end of allCoordinates to get coordinate of pointItem
                end repeat
            end repeat
        end repeat
    end tell
    return allCoordinates
end coordinatesFromGPX

on updateLocationWithInterpolation(simulation, destination, metresPerStep, secondsPerStep)
    if metresPerStep ≤ 0 then error "metresPerStep muss größer als null sein."
    if secondsPerStep < 0 then error "secondsPerStep darf nicht negativ sein."

    tell application "LocationSpoofer"
        if not (is valid coordinate destination) then error "Ungültige Zielkoordinate."
        set currentCoordinate to reported location of simulation
    end tell

    if currentCoordinate is missing value then
        tell application "LocationSpoofer" to relocate simulation to destination
        return 1
    end if

    set updateCount to 0
    repeat
        tell application "LocationSpoofer"
            set remainingDistance to distance from currentCoordinate to destination
        end tell

        if remainingDistance ≤ metresPerStep then
            set nextCoordinate to destination
            set isFinished to true
        else
            set bearingDegrees to my headingBetween(currentCoordinate, destination)
            set nextCoordinate to my coordinateFrom(currentCoordinate, bearingDegrees, metresPerStep)
            set isFinished to false
        end if

        tell application "LocationSpoofer" to relocate simulation to nextCoordinate
        set currentCoordinate to nextCoordinate
        set updateCount to updateCount + 1

        if isFinished then exit repeat
        if secondsPerStep > 0 then delay secondsPerStep
    end repeat
    return updateCount
end updateLocationWithInterpolation

on playGPX(gpxPath, simulation, metresPerStep, secondsPerStep)
    tell application "LocationSpoofer"
        set gpxDocument to load gpx file (POSIX file gpxPath)
    end tell

    try
        set allCoordinates to my coordinatesFromGPX(gpxDocument)
        if (count allCoordinates) is 0 then error "Die GPX-Datei enthält keine Koordinaten."

        set updateCount to 0
        repeat with coordinateItem in allCoordinates
            set updateCount to updateCount + my updateLocationWithInterpolation(¬
                simulation, contents of coordinateItem, metresPerStep, secondsPerStep)
        end repeat
    on error errorMessage number errorNumber
        tell application "LocationSpoofer" to close gpx gpxDocument
        error errorMessage number errorNumber
    end try

    tell application "LocationSpoofer" to close gpx gpxDocument
    return updateCount
end playGPX

on run
    set gpxPath to POSIX path of (choose file with prompt "GPX-Datei auswählen")

    tell application "LocationSpoofer"
        set targetSimulation to missing value
        repeat with currentDevice in every device
            if supports location simulation of currentDevice then
                set targetSimulation to location simulation of currentDevice
                exit repeat
            end if
        end repeat
        if targetSimulation is missing value then ¬
            error "Kein Gerät unterstützt die Standortsimulation."
    end tell

    -- Ungefähr 4 Meter pro Sekunde bewegen (etwa 14,4 km/h).
    return playGPX(gpxPath, targetSimulation, 4.0, 1.0)
end run
```
