---
title: Spoof your location
group: Get started
order: 2
---

To spoof your device location, a device has to be [selected](topic-1-select-device.html) and the *DeveloperDiskImage* files have to be [uploaded](topic-2-developerdiskimage.html) in case of a real iOS device. You should now see a map view on the right side of the window. To set an initial location, long click somewhere on the map. A blue *current location marker* will appear. The location on you device is now changed to the location you just selected.

<img style="border: 1px solid lightgrey; border-radius: 6px;" src="../images/overview.png" alt="no device screen" width="50%"/>

---

**Changing the location**

If you long press on a different point inside the map view, while you already set a spoofed location, you will be asked if you want to [navigate](order-2-order-2-spoofing/topic-2-navigate.html) to the new location or teleport. If you choose teleport, your location is changed to the new coordinates.

<img style="border: 1px solid lightgrey; border-radius: 6px;" src="images/teleport_or_navigate.png" alt="no device screen" width="50%"/>

You can also change the location with the movement controls in the lower-right corner of the map. The outer ring sets the heading. Click the inner *walking person* button to advance a paused trajectory by one step; long-press it, or press Space, to start continuous playback. The button turns blue while playback is running. Clicking the highlighted button pauses playback without changing the heading or discarding an installed route.

The arrow keys also step a paused trajectory. In Natural mode they point north, west, south, or east before stepping. In Traditional mode Up and Down step forward or backward, while Left and Right rotate the heading. During route navigation, the route supplies the direction, so only stepping and playback controls are available.

The **Simulate GPS Uncertainty** preference is independent of playback. When enabled while a trajectory is paused, the reported coordinate occasionally varies around the stable movement location. This uncertainty never advances a route or adds to traveled distance.

<img style="border: 1px solid lightgrey; border-radius: 6px;" src="images/move.png" alt="movement controls inactive" width="auto"/>
<img style="border: 1px solid lightgrey; border-radius: 6px;" src="images/automove.png" alt="movement controls active" width="auto"/>

---

**Stop location spoofing**

To stop spoofing your current location select the reset toolbar item or the menu item `Navigation` → `Reset location`. The blue *current location marker* will now disappear and your device will use the real location again.

<img style="border: 1px solid lightgrey; border-radius: 6px;" src="images/reset.png" alt="no device screen" width="auto"/>

---

**Errors while changing the location**

Errors while changing the location do sometimes occur when the connection to the device fails. Try rebooting your iOS device and see if this solves the problem.
