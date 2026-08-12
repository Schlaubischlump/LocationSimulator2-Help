---json
{
  "metadata": {
    "title": ["Prepare a physical device"],
    "summary": ["Pair a physical device, enable Developer Mode, and mount its compatible developer image."],
    "tags": ["physical device", "pairing", "Developer Mode", "developer image", "mount", "download"]
  },
  "navigation": {"order": 1}
}
---

Before LocationSimulator can send locations to a physical device, the device must be paired, Developer Mode must be enabled when required, and a compatible developer image must be mounted.

## Automatic preparation

Select the physical device in the sidebar. LocationSimulator checks its operating-system version and existing mount state, then uses an installed developer image or downloads a compatible one. A circular progress indicator replaces the device icon during a download, and map commands stay unavailable until preparation succeeds.

<figure class="help-figure">
<img src="images/download_devdiskimage.png" alt="Developer image download progress beside a selected physical device">
<figcaption>The selected device becomes interactive when preparation finishes.</figcaption>
</figure>

LocationSimulator chooses the image format required by the device:

- **Legacy images** use `DeveloperDiskImage.dmg` and `DeveloperDiskImage.dmg.signature`.
- **Personalized images** use `Image.dmg`, `Image.dmg.trustcache`, and `BuildManifest.plist`.

You normally do not need to choose between them. Use [Developer Images settings](../order-3-preferences/topic-3-developer-images.html) only when an automatic download is unavailable or you need to replace a damaged image.

## Manual Device Setup

LocationSimulator usually handles all setup steps automatically or prompts you when action is required, such as entering your password. If automatic setup does not work, select the information button next to a physical device to open **Device Setup**. Depending on the device, this sheet provides actions to:

- Pair the device or restore a pairing record.
- Show the Developer Mode option in Settings.
- Enable Developer Mode and restart the device.
- Request the confirmation needed after restart.

<figure class="help-figure">
<img src="images/device_setup.png" alt="Device Setup sheet with pairing and Developer Mode actions">
<figcaption>Complete only the actions shown as required for the selected device.</figcaption>
</figure>

Developer Mode is required by iOS 16 and later. Keep the device unlocked and respond to prompts on the device while completing setup.

## If an image cannot be mounted

Choose **Refresh and Retry** in the mount error alert. LocationSimulator refreshes its device information and attempts preparation again.

<figure class="help-figure">
<img src="images/developer_image_error.png" alt="Could Not Mount Developer Image alert with Refresh and Retry">
<figcaption>A mount failure can indicate a stale connection, interrupted transfer, or incompatible image.</figcaption>
</figure>

If the retry still fails:

1. Keep the device connected over USB and unlocked.
2. Open **Device Setup** and confirm pairing and Developer Mode.
3. Open **Settings › Developer Images**, remove the suspect installed image, and download it again.
4. Re-select the device.

> **Note:** A reboot or an operating-system update can require the developer image to be mounted again. LocationSimulator handles that when the device is next selected.
