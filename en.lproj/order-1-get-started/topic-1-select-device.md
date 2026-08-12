---json
{
  "metadata": {
    "title": ["Connect and select a device"],
    "summary": ["Connect to LocationSpoofer and select a physical iOS device or running Xcode Simulator."],
    "tags": ["connect", "LocationSpoofer", "device", "iOS", "Simulator", "pairing", "USB", "Wi-Fi"]
  },
  "navigation": {"order": 0}
}
---

LocationSimulator communicates with physical devices and Xcode Simulator through the LocationSpoofer helper running on a Mac.

## Connect to LocationSpoofer

Launch LocationSpoofer before opening LocationSimulator. A helper running on the same Mac connects automatically. When nearby helpers are found, select one and choose **Continue**. The first connection may ask for the six-digit pairing code shown in LocationSpoofer.

> **Tip:** Keep LocationSpoofer running while you use the app. If discovery takes longer than expected, confirm that both apps are on the same Mac or local network.

## Choose from the sidebar

The sidebar separates available targets into two groups:

- **iOS Devices** contains connected physical devices. The subtitle identifies the operating system and whether the connection uses USB or Wi-Fi.
- **Simulators** contains running Xcode Simulator instances.

<figure class="help-figure">
<img src="images/no_device.png" alt="LocationSimulator sidebar showing physical devices and running simulators">
<figcaption>Select a device or Simulator to open its map.</figcaption>
</figure>

USB is preferred when the same physical device is also available over Wi-Fi. A Wi-Fi connection requires an existing pairing record; pair the device over USB first.

## What happens after selection

A Simulator is ready as soon as its map appears. A physical device may need pairing, Developer Mode, or a compatible developer image. LocationSimulator prepares it automatically and temporarily disables device commands while that work is in progress.

Use the information button beside a physical device to open **Device Setup**, where you can pair or restore pairing and complete Developer Mode steps. Continue with [Prepare a physical device](topic-2-developerdiskimage.html) if the map remains unavailable.

If the sidebar is empty, connect and unlock a physical device, accept its trust prompt, or start an Xcode Simulator.
