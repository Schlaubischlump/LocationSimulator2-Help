---json
{
  "metadata": {
    "title": ["Frequently asked questions"],
    "summary": ["Find quick answers about connections, device preparation, developer images, and simulated locations."],
    "tags": ["FAQ", "troubleshooting", "connection", "device", "Developer Mode", "developer image", "location"]
  },
  "navigation": {"order": 1000},
  "presentation": {
    "classes": ["help-faq", "section-support"],
    "eyebrow": "Support"
  }
}
---

Quick answers for connection, device preparation, developer images, and simulated-location behavior.

<details>
<summary>Why can’t LocationSimulator find LocationSpoofer?</summary>
<div class="faq-answer">

Launch LocationSpoofer on a Mac first. A helper on the same Mac connects automatically; a nearby helper must be selected in LocationSimulator and may require the six-digit code displayed by LocationSpoofer. Keep both apps on the same local network and leave the helper running.

</div>
</details>

<details>
<summary>Why does my device not appear in the sidebar?</summary>
<div class="faq-answer">

Connect a physical device over USB, unlock it, and accept any trust prompt. Running Xcode Simulators appear in the **Simulators** group. A physical device can appear over Wi-Fi after it has a saved pairing record; pair it over USB first. When USB and Wi-Fi are both available, LocationSimulator prefers USB.

</div>
</details>

<details>
<summary>Why are the map controls disabled?</summary>
<div class="faq-answer">

A selected physical device may still be pairing, enabling Developer Mode, downloading a developer image, or mounting it. Wait for the progress indicator beside the device to finish. If preparation stops, open **Device Setup** with the information button or choose **Refresh and Retry** in the mount alert. See [Prepare a physical device](order-1-get-started/topic-2-developerdiskimage.html).

</div>
</details>

<details>
<summary>Which developer image does my device need?</summary>
<div class="faq-answer">

LocationSimulator chooses automatically. Older system generations use a legacy `DeveloperDiskImage.dmg` and signature; newer generations use a personalized image, trust cache, and build manifest. Manage downloads and manual imports in [Developer Images settings](order-3-preferences/topic-3-developer-images.html).

</div>
</details>

<details>
<summary>How do I enable Developer Mode?</summary>
<div class="faq-answer">

iOS 16 and later require Developer Mode for this workflow. Open **Device Setup** from the information button beside the device and follow the actions shown. LocationSimulator can reveal the option in Settings, request a restart, and request final confirmation. Keep the device unlocked and respond to its on-device prompts.

</div>
</details>

<details>
<summary>How long does a simulated location last?</summary>
<div class="faq-answer">

LocationSpoofer owns the active simulated location, so it can remain active if the LocationSimulator window is backgrounded or temporarily disconnected. Choose **Navigation › Reset Location** when finished. Rebooting the target or changing its Location Services state can also clear the simulation.

</div>
</details>

<details>
<summary>Can LocationSimulator change altitude?</summary>
<div class="faq-answer">

No. LocationSimulator sends latitude and longitude through Apple’s simulated-location service; it does not provide an altitude control.

</div>
</details>

<details>
<summary>Will it work with a beta operating system?</summary>
<div class="faq-answer">

It depends on device support and developer-image availability. Refresh **Settings › Developer Images** and look for a compatible download. If none is available, a matching trusted image can be imported manually. Beta support can change between builds, so do not assume an image for an earlier beta remains compatible.

</div>
</details>

<details>
<summary>Which Apple platforms are currently supported?</summary>
<div class="faq-answer">

LocationSimulator currently supports iOS devices and iOS Simulator targets. **watchOS and visionOS are not supported.** Support for **tvOS is planned, but it is not currently functional**. Apple Watch, Apple Vision Pro, and Apple TV should therefore not be expected to work with the current release.

</div>
</details>

<details>
<summary>What should I do if changing the location fails?</summary>
<div class="faq-answer">

Confirm that LocationSpoofer is connected, the device is unlocked, preparation has completed, and Developer Mode is enabled where required. Re-select the device to refresh its state. For a mount error, remove and download the developer image again, then use **Refresh and Retry**. The app log can provide details when reporting a repeatable failure.

</div>
</details>

<details>
<summary>Should I use LocationSimulator to cheat in a game or service?</summary>
<div class="faq-answer">

No. LocationSimulator is intended for development and testing. Apps and platform APIs can identify software-simulated locations, and a game or service may restrict or ban accounts that violate its rules. LocationSimulator does not attempt to hide that a location is simulated.

</div>
</details>
