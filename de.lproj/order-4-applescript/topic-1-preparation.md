---json
{
  "metadata": {
    "title": ["Vorbereitung"],
    "summary": ["Erfahre, welche AppleScript-Befehle zu LocationSimulator und welche zu LocationSpoofer gehören."],
    "tags": ["AppleScript", "Automatisierung", "LocationSimulator", "LocationSpoofer", "Skripteditor", "Vorbereitung"]
  },
  "navigation": {"order": 0}
}
---

Die AppleScript-Unterstützung ist danach auf die beiden Anwendungen verteilt, was ein Skript steuert.

## LocationSpoofer: Geräte und wiederverwendbare Werkzeuge

Verwende *LocationSpoofer*, wenn ein Skript direkt mit verbundenen Geräten arbeiten soll, ohne von einem LocationSimulator-Fenster abhängig zu sein. Das Wörterbuch bietet:

- Geräteerkennung, Identität, Verbindung und Informationen zu Fähigkeiten;
- Kopplung, Anfragen für den Entwicklermodus und Einbinden von Entwickler-Images;
- ein Objekt zur Standortsimulation pro Gerät, einschließlich Standortänderung, Zurücksetzen, Ausrichtung, Geschwindigkeit, Bewegungsart, Schritte, Wiedergabe, Navigation, GPS-Ungenauigkeit und Variation der Bewegungsgeschwindigkeit;
- Prüfung von Koordinaten sowie Entfernungs- und Routenberechnung;
- Laden und Untersuchen von GPX-Dateien;
- mathematische Hilfsfunktionen und benannte Speicherbereiche im Arbeitsspeicher.

LocationSpoofer muss laufen, damit diese Befehle sein Backend erreichen können.

## LocationSimulator: Benutzeroberfläche und globale Einstellungen

Verwende *LocationSimulator*, wenn ein Skript die sichtbare Benutzeroberfläche untersuchen oder bedienen soll. Das Wörterbuch bietet:

- den Standardzustand von Fenstern;
- die in der Seitenleiste angezeigten Geräte und das ausgewählte Gerät;
- Sichtbarkeit der Seitenleiste sowie Steuerungen für Kartenstil, Bewegungsart, Geschwindigkeit und Ausrichtung;
- Aktionen zum Fokussieren, Zoomen, Ändern und Zurücksetzen des Standorts sowie für Bewegung, Wiedergabe und Navigation;
- schreibgeschützte Kartenwerte wie gemeldeter Standort und Standortanker, Routenfortschritt, Zeitplanerstatus und Verfügbarkeit von Befehlen;
- alle dauerhaften globalen Einstellungen, einschließlich Darstellung, Bestätigung beim Teleportieren, Bewegungsvariation, GPS-Ungenauigkeit, Bewegungssteuerung, Geschwindigkeitseinheit, Suchverhalten und Standard-Kartenstil.

Die beiden Ebenen überschneiden sich bewusst, wenn eine sichtbare Steuerung einen Gerätebefehl ausführt. Befehle in LocationSimulator folgen dem Weg durch die Benutzeroberfläche und berücksichtigen Bestätigungen, beispielsweise beim Teleportieren oder Zurücksetzen. Befehle in LocationSpoofer arbeiten direkt mit einem bestimmten Gerät. Wenn du in LocationSimulator die globale Einstellung *Bewegungsgeschwindigkeit variieren* oder *GPS-Ungenauigkeit simulieren* änderst, wird diese globale Auswahl erneut angewendet und kann einen zuvor über LocationSpoofer gesetzten Wert für ein einzelnes Gerät überschreiben.

Öffne beide Programme im Bibliotheksfenster des Skripteditors, um ihre vollständigen Wörterbücher anzusehen.
