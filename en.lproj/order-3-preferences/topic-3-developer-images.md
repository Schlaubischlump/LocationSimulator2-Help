---json
{
  "metadata": {
    "title": ["Developer Images"],
    "summary": ["Download, inspect, import, and remove developer images used with physical devices."],
    "tags": ["settings", "developer image", "download", "import", "physical device", "personalized", "legacy"]
  },
  "navigation": {"order": 2}
}
---

Use **Settings › Developer Images** to download, inspect, import, or remove the files that let LocationSimulator communicate with physical devices.

## Installed and available images

Choose an operating system to view its catalog. The pane separates images already installed on this Mac from images available to download.

- Choose **Get** to download an available image. Progress is shown in place and can be cancelled.
- Use the delete button beside an installed image to remove it after confirmation.
- LocationSimulator automatically chooses a compatible installed image when a physical device is selected.

<figure class="help-figure">
<img src="images/diskimages_preferences.png" alt="Developer Images settings with Installed and Available sections">
<figcaption>Catalog availability can differ by operating system and image generation.</figcaption>
</figure>

LocationSimulator periodically refreshes the catalog and keeps a valid cached copy for offline use. If a required image is not listed, use **Add Image Manually…**.

## Import an image manually

Choose **Add Image Manually…**, select the operating system and image generation, then provide every required file:

- A **Legacy** image requires `DeveloperDiskImage.dmg`, its `.signature` file, and the matching operating-system version.
- A **Personalized** image requires `Image.dmg`, `Image.dmg.trustcache`, and `BuildManifest.plist`.

<figure class="help-figure">
<img src="images/add_diskimages.png" alt="Add Image Manually sheet with Legacy and Personalized image options">
<figcaption>LocationSimulator validates the selection before enabling the import action.</figcaption>
</figure>

Use image files from a source you trust and keep each set together. Files from a different operating-system generation will fail to mount.

## Replace a damaged or stale image

Delete the installed image, download it again with **Get**, and re-select the physical device. If mounting still fails, open **Device Setup** to confirm pairing and Developer Mode, then choose **Refresh and Retry** in the mount alert.

For the complete device workflow, see [Prepare a physical device](../order-1-get-started/topic-2-developerdiskimage.html).
