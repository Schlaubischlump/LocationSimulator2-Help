---json
{
  "metadata": {
    "title": ["Follow a GPX file"],
    "summary": ["Open a GPX file and play selected tracks, routes, or waypoints as a simulated route."],
    "tags": ["GPX", "track", "route", "waypoint", "file", "playback", "navigation"]
  },
  "navigation": {"order": 1}
}
---

Load tracks, routes, or waypoints from a GPX file and play the selected coordinates as a LocationSimulator route.

## Open and select GPX content

Choose **File › Open GPX File…** or use the GPX toolbar action. A file with one usable item is selected automatically. When several tracks, segments, routes, or waypoints are available, **Choose GPX Content** presents them in a hierarchical list.

You can select an entire track, individual segments, or several items. Multiple selections are combined in file order.

<figure class="help-figure">
<img src="images/select_route.png" alt="Choose GPX Content sheet with tracks, segments, routes, and waypoints">
<figcaption>Select one or more entries to create the playback route.</figcaption>
</figure>

## Choose how playback starts

For a selection containing more than one coordinate, choose:

- **Teleport to Start and Follow** to place the device at the first GPX coordinate and begin playback.
- **Navigate to Start and Follow** to calculate a connector route from the current location, append the GPX coordinates, and begin playback.

The second option is available when a simulated location already exists and uses the current walking, cycling, or driving movement type for the connector route.

A selection containing only one coordinate sets the location without creating a route.

## Control the route

GPX playback uses the same pause, step, resume, and cancel controls as a calculated route. See [Navigate to a destination](topic-1-navigate.html).

If LocationSimulator cannot find usable coordinates, check that the file contains valid GPX tracks, route points, or waypoints.
