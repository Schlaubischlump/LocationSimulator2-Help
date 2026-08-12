---json
{
  "metadata": {
    "title": ["Movement"],
    "summary": ["Configure teleportation, movement variation, GPS uncertainty, speed units, and keyboard controls."],
    "tags": ["settings", "movement", "teleportation", "GPS uncertainty", "speed", "keyboard", "arrow keys"]
  },
  "navigation": {"order": 1}
}
---

Use **Settings › Movement** to control teleportation confirmation, playback variation, GPS uncertainty, speed units, and arrow-key behavior.

## Location Simulation

- **Confirm Teleportation** always asks before an existing simulated location changes immediately.
- **Vary Movement Speed** randomly varies the configured speed during continuous movement.
- **Simulate GPS Uncertainty** adds small random offsets to imitate real-world GPS accuracy.

<figure class="help-figure">
<img src="images/movement_preferences.png" alt="Movement settings with location simulation, speed, and keyboard controls">
<figcaption>Movement settings affect heading movement, calculated routes, and GPX playback.</figcaption>
</figure>

> **Note:** GPS uncertainty changes only the coordinate reported to the device. It does not advance a route, move the stable location anchor, or add to traveled distance.

## Speed

**Speed Unit** chooses the unit used by movement speed controls and status displays.

## Keyboard Controls

**Arrow Key Behavior** determines how the arrow keys move a paused location:

- **Natural** maps Up, Left, Down, and Right to north, west, south, and east before stepping.
- **Traditional** uses Up and Down to step along the current heading, while Left and Right rotate the heading.

During route navigation, the route supplies the direction, so only the available step and playback actions apply.

For the movement controls themselves, see [Set and move the location](../order-1-get-started/topic-3-spoof-location.html).
