---json
{
  "metadata": {
    "title": ["Navigate to a destination"],
    "summary": ["Calculate and play a realistic walking, cycling, or driving route to a map destination."],
    "tags": ["navigation", "route", "destination", "walking", "cycling", "driving", "playback"]
  },
  "navigation": {"order": 0}
}
---

Create a realistic route from the current simulated location to another point on the map, then play it at a walking, cycling, or driving speed.

## Calculate a route

Set an initial location, choose **Navigation › Movement Type**, and long-press the destination on the map. Select **Navigate Here** to calculate and install the route. Playback starts when the route is ready.

<figure class="help-figure">
<img src="images/navigate.png" alt="LocationSimulator displaying an active route and movement controls">
<figcaption>The route overlay distinguishes the completed and remaining portions of the journey.</figcaption>
</figure>

## Pause, step, and resume

Press Space or click the highlighted movement button to pause without discarding the route. While paused, click the movement button or press Up to advance by one route coordinate. Press Space or long-press the movement button to resume continuous playback.

The route supplies its own direction, so the heading ring is unavailable during route navigation. Movement speed and optional speed variation still apply.

> **Important:** A short click pauses an active route. Long-pressing the movement button while a route is playing cancels the route and returns to paused heading movement.

## Cancel without resetting

Choose **Navigation › Cancel Navigation** to discard the route while keeping the current simulated coordinate. The movement controls return to heading mode and remain paused.

**Reset Location** is different: it removes both the route and the simulated coordinate.

## Repeat a route

Click the route repetition button to cycle through **Off**, **Loop**, and **Autoreverse**, or select a mode under **Navigation › Route Repeat Mode**. Loop and Autoreverse highlight the toolbar button.

- **Off** ends navigation at the destination.
- **Loop** jumps back to the beginning and follows the route again. The jump does not add to traveled distance.
- **Autoreverse** follows the route back from the destination and reverses again at each endpoint.

Paused navigation stays paused when repeating; continuous playback keeps running. Empty routes and routes with no movement stop.
