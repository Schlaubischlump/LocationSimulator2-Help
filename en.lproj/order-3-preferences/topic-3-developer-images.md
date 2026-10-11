---json
{
  "metadata": {
    "title": ["Developer Images"],
    "summary": ["Download, inspect, import, and remove developer images used with physical devices."],
    "tags": ["settings", "developer image", "download", "import", "physical device", "personalized", "legacy", "Cryptex"]
  },
  "navigation": {"order": 2}
}
---

Use **Settings › Developer Images** to download, inspect, import, or remove the files used to prepare physical devices.

## Installed and available images

The pane separates complete bundles in LocationSimulator’s local library from bundles available to download. Currently, the platform selector exposes iOS.

**Installed** means the files are stored locally where LocationSimulator is running. It does not describe which image is active on a connected device. Downloading a bundle here does not install it on a physical device, and deleting it here does not remove an image already active on a device.

- **Cryptex** and **Personalized** are separate entries and can both be downloaded. Each is shared across the supported iOS releases that use its format.
- **Legacy** entries are identified by their operating-system version.
- Choose **Get** to download an available bundle. The button becomes a progress ring with a cancel control.
- After every required component has downloaded and the bundle has passed validation, the entry moves to **Installed** and displays its size.
- Use the delete button beside an installed bundle to remove its local files after confirmation. Its catalog entry then becomes available to download again.

<figure class="help-figure">
<img src="images/diskimages_preferences.png" alt="Developer Images settings with Installed and Available sections">
<figcaption>Installed entries describe the local image library, not the connected device’s installation.</figcaption>
</figure>

Downloads use staging storage. Before a bundle is added to the library, every required file must exist and have a nonzero size. Cryptex manifests and available component checksums are validated when the files are loaded for installation.

## Downloads shared with device preparation

LocationSimulator uses one download job per bundle. If device preparation is already downloading Cryptex and you choose **Get** for Cryptex in settings, settings joins that job. Cancelling the shared job stops the download for all callers, including device preparation.

An already-open settings page does not automatically show progress for downloads started by device preparation or refresh its list when those downloads finish. Choosing **Get** joins an active job and shows its progress; reopening the pane reloads the library.

LocationSimulator periodically refreshes the catalog and keeps a valid cached copy for offline use. Older catalogs that omit Cryptex are supplemented by the bundled Cryptex entry. If a required bundle is unavailable, use **Add Image Manually…**.

## Import an image manually

Choose **Add Image Manually…**, select the image format, and provide every required file:

- A **Legacy** image requires `DeveloperDiskImage.dmg`, `DeveloperDiskImage.dmg.signature`, and the matching operating-system version.
- A **Personalized** image requires `Image.dmg`, `Image.dmg.trustcache`, and `BuildManifest.plist`.
- A **Cryptex** image requires `Image.dmg`, `Image.dmg.trustcache`, `BuildManifest.plist`, `Image.dmg.cryptex_info`, and `Image.dmg.root_hash`.

<figure class="help-figure">
<img src="images/add_diskimages.png" alt="Manual developer-image import form with file selection controls">
<figcaption>Select all required files from one bundle before adding the image.</figcaption>
</figure>

Use files from a source you trust and keep each bundle together. Imported bundles are checked for all required, nonempty files. When loaded for installation, Cryptex bundles must contain a valid Cryptex build identity and match any component checksums in the manifest. Personalized and Cryptex assets are not interchangeable. Importing a complete bundle with an identity already in the library is rejected; delete the existing entry first if you intend to replace it.

## Replace a damaged or stale image

To replace local files, delete the installed entry and download it again with **Get**. This does not replace an image already active on the physical device.

If device preparation reports an installation error, choose **Refresh and Retry**. The app downloads and validates fresh compatible files first, then removes the active device image and installs the refreshed bundle. A failed download leaves the active device image untouched.

For the complete device workflow, see [Prepare a physical device](../order-1-get-started/topic-2-developerdiskimage.html).
