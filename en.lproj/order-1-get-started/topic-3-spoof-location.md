---json
{
  "metadata": {
    "title": ["Set and move the location"],
    "summary": ["Set an initial simulated coordinate, move manually, or start continuous movement."],
    "tags": ["location", "teleport", "movement", "coordinate", "heading", "speed", "reset"]
  },
  "navigation": {"order": 2}
}
---

After selecting a ready device or Simulator, use the map to set an initial coordinate and control how the simulated location changes.

## Set the first location

Long-press the map for about half a second. The location marker appears at that coordinate and the selected device begins reporting it.

<figure class="help-figure">
<img src="images/location_marker.png" alt="LocationSimulator map with an active simulated location">
<figcaption>The marker shows the location currently reported to the selected device.</figcaption>
</figure>

You can also use **Navigation › Enter Coordinates**, choose **Use This Device’s Location**, select a recent location, or use search. In **Settings › General**, the **Selecting a Result** option determines whether a search result only focuses the map or immediately changes the simulated location.

## Set Location or Navigate Here

Long-press another point after a location is active. Choose:

- **Set Location** to move there immediately.
- **Navigate Here** to calculate a route from the current location.

<figure class="help-figure">
<img src="images/teleport_or_navigate.png" alt="Map action sheet offering Set Location and Navigate Here">
<figcaption>Teleportation can require confirmation when Confirm Teleportation is enabled.</figcaption>
</figure>

For route behavior, see [Navigate to a destination](../order-2-spoofing/topic-1-navigate.html).

## Move manually or continuously

The direction ring and center movement button control heading-based movement:

- Drag or click the outer ring to set a heading.
- Click the center button while paused to move one step.
- Long-press the center button, or press Space, to start continuous movement.
- Click the highlighted center button, or press Space again, to pause without losing the heading.

Choose **Navigation › Movement Type** to walk, cycle, or drive, and use **Movement Speed** to adjust playback.

<div class="image-pair">
<figure class="help-figure">
<img src="images/move.png" alt="Movement controls paused with a selected heading">
<figcaption>Paused movement</figcaption>
</figure>
<figure class="help-figure">
<img src="images/automove.png" alt="Movement controls highlighted during continuous playback">
<figcaption>Continuous playback</figcaption>
</figure>
</div>

Arrow-key behavior is configurable in **Settings › Movement**. **Natural** mode maps the arrows to cardinal directions before stepping. **Traditional** mode uses Up and Down to step along the heading and Left and Right to rotate it.

**Simulate GPS Uncertainty** varies the reported coordinate around the stable movement location. It never advances a route or adds to traveled distance.

## Stop simulating

Choose **Navigation › Reset Location** or use the reset toolbar action. Confirm the reset to remove the simulated location and return control to the device’s normal location services.

<figure class="help-figure">
<img src="images/reset.png" alt="Reset Location confirmation in LocationSimulator">
<figcaption>Reset removes the current route and simulated coordinate.</figcaption>
</figure>

If a location command fails, confirm that LocationSpoofer is still connected and that the physical device has finished preparation. Re-selecting the device refreshes its state; repeated physical-device failures are usually best diagnosed in **Device Setup**.
