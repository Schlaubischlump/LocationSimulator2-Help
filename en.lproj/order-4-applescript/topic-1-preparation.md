---json
{
  "metadata": {
    "title": ["Preparation"],
    "summary": ["Learn which AppleScript commands belong to LocationSimulator and which belong to LocationSpoofer."],
    "tags": ["AppleScript", "automation", "LocationSimulator", "LocationSpoofer", "Script Editor", "preparation"]
  },
  "navigation": {"order": 0}
}
---

AppleScript support is split between the two applications according to what a script controls.

## LocationSpoofer: devices and reusable utilities

Use *LocationSpoofer* when a script must work directly with connected devices without depending on a LocationSimulator window. Its dictionary provides:

- device discovery, identity, connection and capability information;
- pairing, Developer Mode requests, and developer-image mounting;
- one location-simulation object per device, including relocation, reset, heading, speed, movement type, stepping, playback, navigation, GPS uncertainty, and movement-speed variance;
- coordinate validation, distance, and route calculation;
- GPX loading and inspection;
- mathematical helpers and named in-memory storage.

LocationSpoofer must be running before these commands can reach its backend.

## LocationSimulator: interface and global preferences

Use *LocationSimulator* when a script must inspect or operate the visible interface. Its dictionary provides:

- standard window state;
- the devices displayed in the sidebar and the selected device;
- sidebar visibility, map style, movement type, speed, and heading controls;
- focus, zoom, relocation, reset, movement, playback, and navigation actions;
- read-only map projections such as reported and anchor locations, route progress, scheduler state, and command availability;
- all persistent global preferences, including appearance, teleport confirmation, movement variation, GPS uncertainty, movement controls, speed unit, search behavior, and the default map style.

The two levels intentionally overlap where a visible control invokes a device operation. LocationSimulator commands follow the UI path and respect UI such as teleport/reset confirmation. LocationSpoofer commands are direct per-device operations. Changing the global *vary movement speed* or *simulate GPS uncertainty* preference in LocationSimulator reapplies that global choice and may override a per-device value previously set through LocationSpoofer.

Open each application in Script Editor’s Library window to browse its complete dictionary.
