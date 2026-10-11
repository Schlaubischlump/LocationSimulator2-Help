---json
{
  "metadata": {
    "title": ["Beispiele zur direkten Gerätesteuerung"],
    "summary": ["Steuere Geräte mit AppleScript direkt über LocationSpoofer, ohne die Benutzeroberfläche von LocationSimulator zu verwenden."],
    "tags": ["AppleScript", "Automatisierung", "LocationSpoofer", "Gerät", "direkt", "Route", "Bewegung"]
  },
  "navigation": {"order": 2},
  "presentation": {"classes": ["applescript-examples"]}
}
---

## Verbundene Geräte auflisten

LocationSpoofer kennzeichnet Geräte mit einer um die Geräteart ergänzten ID. Dadurch bleiben ein physisches Gerät und ein Simulator mit derselben UDID unterscheidbar.

``` applescript
tell application "LocationSpoofer"
    -- Diesen Block einmal für jedes verbundene Gerät wiederholen.
    -- AppleScript verwendet "currentDevice" als Referenz auf das jeweilige Listenelement.
    repeat with currentDevice in every device
        -- "get" fragt LocationSpoofer nach dem tatsächlichen Wert jeder Eigenschaft.
        -- Ohne "get" würde log die nicht aufgelösten Eigenschaftsreferenzen anzeigen.
        -- Das Zeichen ¬ setzt diesen Befehl in der nächsten Zeile fort.
        set deviceDetails to {get id of currentDevice, get udid of currentDevice, ¬
            get name of currentDevice, get device kind of currentDevice, ¬
            get connection type of currentDevice}

        -- Die fertige Werteliste im Protokoll des Skripteditors anzeigen.
        log deviceDetails
    end repeat
end tell
```

## Physische Geräte koppeln und versetzen

Kopplung und Standortsimulation sind getrennte Objekte. Mithilfe der Fähigkeiten kann ein Skript vermeiden, nicht unterstützte Aktionen zu senden.

``` applescript
tell application "LocationSpoofer"
    -- Jedes verbundene Gerät nacheinander prüfen.
    repeat with currentDevice in every device
        -- Simulatoren müssen nicht gekoppelt werden; hier nur physische Geräte behandeln.
        if device kind of currentDevice is physical device then
            -- Vor der Verwendung prüfen, ob das Gerät eine Aktion unterstützt.
            if supports pairing of currentDevice then
                pair device currentDevice
            end if

            if supports location simulation of currentDevice then
                set simulation to location simulation of currentDevice
                -- Koordinaten verwenden die Reihenfolge {Breitengrad, Längengrad}.
                relocate simulation to {20.632784, 18.007621}
                -- Den simulierten Standort zwei Sekunden aktiv lassen.
                delay 2
                -- Die Simulation beenden und zum echten Gerätestandort zurückkehren.
                reset simulation simulation
            end if
        end if
    end repeat
end tell
```

## Bewegung eines Geräts konfigurieren

Diese Werte gehören zur Simulation eines einzelnen Geräts in der Hilfsapp. Eine spätere Änderung globaler Einstellungen in LocationSimulator kann die dort gewählte Bewegungsvariation oder GPS-Ungenauigkeit erneut anwenden.

``` applescript
tell application "LocationSpoofer"
    -- Das erste Gerät in der Liste von LocationSpoofer verwenden.
    -- Diese Zeile erzeugt einen Fehler, wenn kein Gerät verbunden ist.
    set simulation to location simulation of first device

    -- Die simulierte Bewegung konfigurieren. Eine Ausrichtung von 90 Grad zeigt nach Osten.
    set movement type of simulation to cycle
    set heading of simulation to 90
    set speed of simulation to 5.5 -- Meter pro Sekunde

    -- Die Geschwindigkeit zufällig zwischen 90 % und 110 % des obigen Werts variieren.
    set movement speed variance simulation variance range {0.9, 1.1}

    -- Eine GPS-Abweichung von 1–4 Metern hinzufügen und alle 0,5–2 Sekunden aktualisieren.
    configure GPS uncertainty simulation offset range {1.0, 4.0} interval range {0.5, 2.0}

    -- Den simulierten Standort einen Schritt vorwärts bewegen.
    step movement simulation
end tell
```

## Route berechnen und verfolgen

Dieses Beispiel fragt MapKit nach einer Fußgängerroute, versetzt das erste Gerät an die gewünschte Startkoordinate und folgt dem berechneten Straßen- oder Wegverlauf. Das vorherige Versetzen ist wichtig, wenn das Gerät bereits einen simulierten Standort hat. Andernfalls beginnt die Navigation dort und zeichnet eine direkte Verbindung zur ersten Routenkoordinate. Die Schleife lässt das Skript warten, bis die Routenwiedergabe am Ziel pausiert.

``` applescript
tell application "LocationSpoofer"
    -- Die Standortsimulation des ersten verbundenen Geräts verwenden.
    set simulation to location simulation of first device

    -- Die Routenwiederholung gehört zu dieser Gerätesimulation.
    set route repeat mode of simulation to autoreverse

    -- Den beiden Koordinaten eindeutige Namen geben, damit der Start wiederverwendet werden kann.
    set startCoordinate to {48.1372, 11.5756}
    set destinationCoordinate to {48.1456, 11.5658}

    -- Eine Fußgängerroute berechnen. Koordinaten sind {Breitengrad, Längengrad}.
    -- Das Zeichen ¬ setzt diesen Befehl in der nächsten Zeile fort.
    set routeCoordinates to calculate route from startCoordinate ¬
        to destinationCoordinate movement type walk

    -- Zuerst zum gewünschten Start versetzen, dann der MapKit-Route folgen.
    -- Ohne "relocating to" würde ein vorhandener simulierter Standort durch
    -- eine gerade Linie mit der ersten Routenkoordinate verbunden.
    start navigation simulation route routeCoordinates relocating to startCoordinate

    -- Warten, solange LocationSpoofer die Route aktiv wiedergibt.
    -- Eine abgeschlossene Route bleibt ausgewählt, ihr Wiedergabestatus wird jedoch pausiert.
    -- Die kurze Verzögerung verhindert eine ununterbrochene Abfrage.
    repeat while playback state of simulation is playback playing
        delay 0.5
    end repeat

    -- Nur die zurückgelegte Strecke löschen; Route und Standort beibehalten.
    reset traveled distance simulation
end tell
```

## Speicher- und GPX-Werkzeuge verwenden

Dieses Beispiel zeigt zwei unabhängige Werkzeuge. Der erste Teil öffnet einen benannten Speicherbereich, speichert und liest einen Ausführungszähler und hält fest, ob der Schlüssel neu war. Der zweite Teil lädt eine GPX-Datei, liest ihre Routen und schließt das Dokument. Die Datei wird untersucht, aber keine Navigation gestartet.

``` applescript
tell application "LocationSpoofer"
	-- Einen benannten Speicherbereich öffnen, den Skripte während der Laufzeit von LocationSpoofer teilen.
	-- Sein Inhalt wird verworfen, wenn LocationSpoofer beendet wird.
	set scriptState to open storage name "My Script"
	
	-- "wasNew" ist true, wenn "run count" vor diesem Befehl nicht vorhanden war.
	set wasNew to store scriptState key "run count" value 1
	
	-- Den gespeicherten Wert lesen. 0 verwenden, wenn der Schlüssel nicht gefunden wird.
	set runCount to read scriptState key "run count" default 0
	
	-- Diesen Beispielpfad durch den vollständigen Pfad zur eigenen GPX-Datei ersetzen.
	set gpxDocument to load gpx file (POSIX file "/Users/David/Downloads/dummy_all_gpx_types.gpx")
	
	-- Die Routen aus der Datei lesen. Dadurch wird keine Navigation gestartet.
	set importedRoutes to routes of gpxDocument
	repeat with myRoute in importedRoutes
		repeat with myRoutePoint in every route point of myRoute
			log {get latitude of myRoutePoint, get longitude of myRoutePoint}
		end repeat
	end repeat
	-- Das geladene GPX-Dokument freigeben, wenn es nicht mehr benötigt wird.
	close gpx gpxDocument
end tell
```

## Cryptex-Entwickler-Image installieren

Übergib die vier Cryptex-Dateien und ihr Build-Manifest einzeln. Ersetze die
Beispielpfade durch deine Dateipfade. Dateinamen aus Apple-Restore-Paketen können
von den hier gezeigten vereinheitlichten Downloadnamen abweichen. Lass das physische Gerät verbunden
und aktiviere den Entwicklermodus vor dem Ausführen des Skripts. Dieses Beispiel
wählt das erste physische Gerät aus. Verwende stattdessen dessen ID, wenn mehrere
Geräte verbunden sind.

``` applescript
tell application "LocationSpoofer"
    set targetDevice to first device whose device kind is physical device
    pair device targetDevice
    if developer mode enabled of targetDevice is false then
        error "Aktiviere vor der Installation den Entwicklermodus auf dem Gerät."
    end if

    -- Ein bereits auf dem Gerät installiertes Entwickler-Image weiterverwenden.
    if developer image mounted of targetDevice is false then
        mount cryptex developer image targetDevice ¬
            image (POSIX file "/path/to/Image.dmg") ¬
            trust cache (POSIX file "/path/to/Image.dmg.trustcache") ¬
            cryptex info (POSIX file "/path/to/Image.dmg.cryptex_info") ¬
            root hash (POSIX file "/path/to/Image.dmg.root_hash") ¬
            build manifest (POSIX file "/path/to/BuildManifest.plist")
    end if
    log (get developer image mounted of targetDevice)
end tell
```

Der Befehl prüft das Paket, fordert das gerätespezifische Signaturticket an und
installiert das DDI über den Cryptex-Dienst des Geräts. Der Dienst muss verfügbar
sein. Ein personalisiertes Paket wird dabei nicht in Cryptex umgewandelt. Ein
Paket mit den vereinheitlichten Downloadnamen enthält `BuildManifest.plist`,
`Image.dmg`, `Image.dmg.trustcache`, `Image.dmg.cryptex_info` und
`Image.dmg.root_hash`.

`developer image mounted` erkennt beide modernen Installationsverfahren.
`unmount developer image targetDevice` entfernt das aktive Entwickler-Image über
den passenden Dienst. Heruntergeladene Bibliotheksdateien werden dabei nicht
gelöscht. Das Beispiel verwendet ein vorhandenes Image weiter, anstatt es zu
ersetzen. Wenn du es gezielt ersetzen möchtest, entferne es zuerst und führe
den Installationsbefehl anschließend mit einem vollständigen kompatiblen Paket
aus.

Das AppleScript-Wörterbuch von LocationSimulator steuert dessen sichtbare
Benutzeroberfläche. Die direkte Image-Installation gehört zu LocationSpoofer.
Die automatische Einrichtung wird unter [Physisches Gerät
vorbereiten](../order-1-get-started/topic-2-developerdiskimage.html) beschrieben.
