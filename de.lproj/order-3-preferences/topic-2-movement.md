---json
{
  "metadata": {
    "title": ["Bewegung"],
    "summary": ["Konfiguriere Teleportieren, Bewegungsvariation, GPS-Ungenauigkeit, Geschwindigkeitseinheiten und Tastatursteuerung."],
    "tags": ["Einstellungen", "Bewegung", "Teleportieren", "GPS-Ungenauigkeit", "Geschwindigkeit", "Tastatur", "Pfeiltasten"]
  },
  "navigation": {"order": 1}
}
---

Unter **Einstellungen › Bewegung** steuerst du die Bestätigung beim Teleportieren, Variationen der Wiedergabe, GPS-Ungenauigkeit, Geschwindigkeitseinheiten und das Verhalten der Pfeiltasten.

## Standortsimulation

- **Teleportieren bestätigen** fragt immer nach, bevor ein vorhandener simulierter Standort unmittelbar geändert wird.
- **Bewegungsgeschwindigkeit variieren** verändert die eingestellte Geschwindigkeit während einer fortlaufenden Bewegung zufällig.
- **GPS-Ungenauigkeit simulieren** fügt kleine zufällige Abweichungen hinzu, um die Genauigkeit eines echten GPS nachzuahmen.

<figure class="help-figure">
<img src="images/movement_preferences.png" alt="Bewegungseinstellungen mit Standortsimulation, Geschwindigkeit und Tastatursteuerung">
<figcaption>Bewegungseinstellungen wirken sich auf richtungsbasierte Bewegungen, berechnete Routen und GPX-Wiedergaben aus.</figcaption>
</figure>

> **Hinweis:** Die GPS-Ungenauigkeit verändert nur die dem Gerät gemeldete Koordinate. Sie setzt keine Route fort, verschiebt nicht den stabilen Standortanker und erhöht nicht die zurückgelegte Strecke.

## Geschwindigkeit

**Geschwindigkeitseinheit** wählt die Einheit für die Steuerung und Anzeige der Bewegungsgeschwindigkeit.

## Tastatursteuerung

**Verhalten der Pfeiltasten** legt fest, wie die Pfeiltasten einen pausierten Standort bewegen:

- **Natürlich** ordnet Auf, Links, Ab und Rechts vor dem Schritt Norden, Westen, Süden und Osten zu.
- **Traditionell** bewegt mit Auf und Ab entlang der aktuellen Ausrichtung, während Links und Rechts die Ausrichtung drehen.

Während einer Routennavigation gibt die Route die Richtung vor. Deshalb gelten nur die jeweils verfügbaren Schritt- und Wiedergabeaktionen.

Mehr zu den Bewegungssteuerungen findest du unter [Standort festlegen und bewegen](../order-1-get-started/topic-3-spoof-location.html).
