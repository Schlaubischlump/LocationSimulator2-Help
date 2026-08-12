# LocationSimulator Help

This folder contains the localized Markdown source and build tooling for
LocationSimulator's in-app help viewer.

## Structure

- `en.lproj` is the development localization and canonical navigation tree.
- `de.lproj` contains the German translation using the same relative paths.
- `generate_universal_help.py` converts every discovered `*.lproj` directory
  into the indexed format consumed by `AppleUniversalHelp`.
- `styles.css` provides the shared responsive light and dark appearance.

Each localization may contain Markdown pages at its root and one level of
section directories. A section directory must contain `_section.md`. Asset
directories do not appear in navigation. Nonlocalized assets from `en.lproj`
are copied as fallbacks and may be overridden by files in another locale.

## Page metadata

Every page starts with a JSON header:

```markdown
---json
{
  "metadata": {
    "title": ["Page title"],
    "summary": ["A concise localized search-result summary."],
    "tags": ["localized", "search", "terms"]
  },
  "navigation": {"order": 10},
  "presentation": {
    "classes": ["optional-page-class"],
    "eyebrow": "Optional localized eyebrow"
  }
}
---

Page content starts here.
```

The `metadata` object is copied directly to the generated `.html.json` file.
`presentation` is optional. All pages receive the structural `help-topic`
class automatically.

## Section metadata

A direct child directory becomes an expandable sidebar section when it has an
`_section.md` file:

```markdown
---json
{
  "title": "Section title",
  "navigation": {"order": 20},
  "presentation": {
    "classes": ["section-style"],
    "eyebrow": "Localized section eyebrow"
  }
}
---
```

Presentation values on the section are inherited by its pages. Nested help
sections are intentionally unsupported by `AppleUniversalHelp` and cause a
build error.

## Add or translate content

To add a root page, create a Markdown file at the localization root. To add a
section, create a direct child directory with `_section.md`; any other
Markdown files directly inside it become its pages. Ordering comes from
`navigation.order`, with filenames as a deterministic tie-breaker. No build
script changes are needed when content is added.

English and German must have identical page and section paths and ordering.
Translate all user-facing metadata, Markdown, image alt text, and image
captions. Put localized screenshots at the matching path under `de.lproj`;
until then, the English image is used as a fallback.

## Build and validate

From this folder, run:

```sh
make validate
make test
make
```

The build writes `en.lproj/Help.help` and `de.lproj/Help.help` below
`../LocationSimulator2/App/Resources`. The main Xcode target invokes the same
generator through `Scripts/build-help.sh` before its resource phase.

Validation rejects malformed JSON, missing metadata, unsupported nested
sections, localization structure mismatches, broken page links, and missing
assets.

## Screenshot checklist

Keep screenshots free of personal device names, pairing codes, coordinates,
and other identifying information. Capture PNGs at Retina resolution, use the
same window size and appearance throughout a set, and leave enough space
around menus or sheets for their relationship to the main window to be clear.

| English fallback path | Capture |
| --- | --- |
| `en.lproj/images/overview.png` | Main window with a selected device, an active simulated location, and the complete movement HUD. |
| `en.lproj/images/devdiskimage.png` | Default Apple .dmg icon. |
| `en.lproj/order-1-get-started/images/no_device.png` | Sidebar with iOS Devices and Simulators visible, but no selected device. |
| `en.lproj/order-1-get-started/images/download_devdiskimage.png` | Sidebar where one device has a Developer-image download progress. |
| `en.lproj/order-1-get-started/images/device_setup.png` | Current Device information sheet. |
| `en.lproj/order-1-get-started/images/developer_image_error.png` | Mount failure with Refresh and Retry. |
| `en.lproj/order-1-get-started/images/teleport_or_navigate.png` | Set Location and Navigate Here actions. |
| `en.lproj/order-1-get-started/images/move.png` | Paused heading movement. |
| `en.lproj/order-1-get-started/images/automove.png` | Active continuous movement. |
| `en.lproj/order-1-get-started/images/reset.png` | Toolbar group where the reset icon is circled in red. |
| `en.lproj/order-2-spoofing/images/navigate.png` | Active route and playback controls. |
| `en.lproj/order-2-spoofing/images/select_route.png` | Expanded GPX content selection. |
| `en.lproj/order-3-preferences/images/general_preferences.png` | General settings. |
| `en.lproj/order-3-preferences/images/movement_preferences.png` | Movement settings. |
| `en.lproj/order-3-preferences/images/diskimages_preferences.png` | Installed and Available developer images settings. |
| `en.lproj/order-3-preferences/images/add_diskimages.png` | Add Image Manually sheet with selected Personalized tab. |
