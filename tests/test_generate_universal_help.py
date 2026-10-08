from __future__ import annotations

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import generate_universal_help as helpgen


def markdown(header: dict[str, object], body: str = "") -> str:
    return f"---json\n{json.dumps(header, ensure_ascii=False, indent=2)}\n---\n\n{body}\n"


def page_header(title: str, summary: str, order: int = 0) -> dict[str, object]:
    return {
        "metadata": {
            "title": [title],
            "summary": [summary],
            "tags": [title, "Suche"],
        },
        "navigation": {"order": order},
    }


class HelpGeneratorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    def write_localization(self, identifier: str, translated: bool = False) -> Path:
        locale = self.root / "sources" / f"{identifier}.lproj"
        section = locale / "guide"
        assets = section / "images"
        assets.mkdir(parents=True)

        home_title = "Hilfe" if translated else "Help"
        page_title = "Gerät wählen" if translated else "Choose a device"
        (locale / "index.md").write_text(
            markdown(page_header(home_title, f"{home_title} summary"), "Open the guide."),
            encoding="utf-8",
        )
        (section / "_section.md").write_text(
            markdown(
                {
                    "title": "Anleitung" if translated else "Guide",
                    "navigation": {"order": 1},
                    "presentation": {"eyebrow": "Anleitung" if translated else "Guide"},
                }
            ),
            encoding="utf-8",
        )
        (section / "device.md").write_text(
            markdown(
                page_header(page_title, f"{page_title} summary"),
                '<img src="images/device.png" alt="Device">',
            ),
            encoding="utf-8",
        )
        if not translated:
            (assets / "device.png").write_bytes(b"image")
        return locale

    def test_json_metadata_is_written_without_inference(self) -> None:
        self.write_localization("en")
        self.write_localization("de", translated=True)
        output = self.root / "output"

        helpgen.build_localizations(self.root / "sources", output)

        metadata_path = output / "de.lproj" / "Help.help" / "guide" / "device.html.json"
        self.assertEqual(
            json.loads(metadata_path.read_text(encoding="utf-8")),
            {
                "title": ["Gerät wählen"],
                "summary": ["Gerät wählen summary"],
                "tags": ["Gerät wählen", "Suche"],
            },
        )

    def test_existing_apple_universal_help_layout_and_asset_fallback(self) -> None:
        self.write_localization("en")
        self.write_localization("de", translated=True)
        output = self.root / "output"

        helpgen.build_localizations(self.root / "sources", output)
        german = output / "de.lproj" / "Help.help"

        self.assertEqual(json.loads((german / "index.json").read_text()), ["index.html", "guide"])
        self.assertEqual(json.loads((german / "guide" / "index.json").read_text()), ["device.html"])
        self.assertEqual(json.loads((german / "guide" / "title.json").read_text()), "Anleitung")
        self.assertEqual((german / "guide" / "images" / "device.png").read_bytes(), b"image")
        html = (german / "guide" / "device.html").read_text(encoding="utf-8")
        self.assertIn('<html lang="de">', html)
        self.assertIn('<div class="help-eyebrow">Anleitung</div>', html)

    def test_localizations_must_have_identical_structure_and_order(self) -> None:
        self.write_localization("en")
        german = self.write_localization("de", translated=True)
        (german / "guide" / "device.md").unlink()
        (german / "guide" / "other.md").write_text(
            markdown(page_header("Andere Seite", "Zusammenfassung"), "Inhalt"),
            encoding="utf-8",
        )

        with self.assertRaisesRegex(helpgen.HelpBuildError, "does not match"):
            helpgen.build_localizations(self.root / "sources", self.root / "output", validate_only=True)

    def test_localizations_must_have_identical_root_order(self) -> None:
        self.write_localization("en")
        german = self.write_localization("de", translated=True)
        (german / "guide" / "_section.md").write_text(
            markdown({"title": "Anleitung", "navigation": {"order": -1}}),
            encoding="utf-8",
        )

        with self.assertRaisesRegex(helpgen.HelpBuildError, "does not match"):
            helpgen.build_localizations(self.root / "sources", self.root / "output", validate_only=True)

    def test_nested_markdown_sections_are_rejected(self) -> None:
        english = self.write_localization("en")
        nested = english / "guide" / "nested"
        nested.mkdir()
        (nested / "page.md").write_text(
            markdown(page_header("Nested", "Nested summary"), "Nested content"),
            encoding="utf-8",
        )

        with self.assertRaisesRegex(helpgen.HelpBuildError, "nested help sections"):
            helpgen.discover_localization(english)

    def test_broken_internal_links_are_rejected(self) -> None:
        english = self.write_localization("en")
        page = english / "guide" / "device.md"
        page.write_text(
            markdown(page_header("Choose a device", "Summary"), "[Missing](missing.html)"),
            encoding="utf-8",
        )
        localization = helpgen.discover_localization(english)

        with self.assertRaisesRegex(helpgen.HelpBuildError, "broken page link"):
            helpgen.validate_references(localization, english)

    def test_applescript_blocks_include_script_editor_action_and_resource(self) -> None:
        english = self.write_localization("en")
        german = self.write_localization("de", translated=True)
        source = 'tell application "LocationSimulator"\n    launch\nend tell'
        for localization in (english, german):
            page = localization / "guide" / "device.md"
            page.write_text(
                markdown(page_header("Script", "Script summary"), f"``` applescript\n{source}\n```"),
                encoding="utf-8",
            )
        output = self.root / "output"

        helpgen.build_localizations(self.root / "sources", output)

        english_help = output / "en.lproj" / "Help.help" / "guide"
        html = (english_help / "device.html").read_text(encoding="utf-8")
        self.assertIn("Open in Script Editor", html)
        self.assertIn(
            "locationsimulator://open-applescript?resource=guide%2Fscripts%2Fdevice-1.applescript",
            html,
        )
        self.assertEqual(
            (english_help / "scripts" / "device-1.applescript").read_text(encoding="utf-8"),
            f"{source}\n",
        )
        german_html = (
            output / "de.lproj" / "Help.help" / "guide" / "device.html"
        ).read_text(encoding="utf-8")
        self.assertIn("Im Skripteditor öffnen", german_html)

    def test_useful_handler_examples_are_localized_and_exported(self) -> None:
        source_root = Path(__file__).resolve().parents[1]
        output = self.root / "output"

        helpgen.build_localizations(source_root, output)

        expected_handlers = {
            "selectFirstDevice",
            "waitForMap",
            "firstMap",
            "toggleSidebar",
            "setDefaultLocation",
            "rotateHeading",
            "resetLocation",
            "moveLocation",
            "toggleAutoMove",
            "cycleRouteRepeatMode",
            "toggleAutoFocus",
            "waitForLocationChange",
            "navigateTo",
            "requestLocationChange",
            "headingBetween",
            "coordinateFrom",
            "coordinatesFromGPX",
            "updateLocationWithInterpolation",
            "playGPX",
        }

        for identifier in ("en", "de"):
            source = (
                source_root
                / f"{identifier}.lproj"
                / "order-4-applescript"
                / "topic-3-useful-handlers.md"
            ).read_text(encoding="utf-8")
            blocks = re.findall(r"``` applescript\n(.*?)\n```", source, flags=re.DOTALL)
            self.assertEqual(len(blocks), 3)
            combined_source = "\n".join(blocks)
            self.assertEqual(
                set(re.findall(r"^on ([A-Za-z][A-Za-z0-9]*)\(", combined_source, flags=re.MULTILINE)),
                expected_handlers,
            )
            self.assertEqual(combined_source.count("\non run\n"), 3)
            self.assertNotIn('tell application "LocationSimulator.app"', combined_source)
            self.assertNotIn("«event", combined_source)
            self.assertNotIn("«class", combined_source)

            generated = output / f"{identifier}.lproj" / "Help.help" / "order-4-applescript"
            navigation = json.loads((generated / "index.json").read_text(encoding="utf-8"))
            self.assertEqual(navigation[-1], "topic-3-useful-handlers.html")
            for index, block in enumerate(blocks, start=1):
                exported = generated / "scripts" / f"topic-3-useful-handlers-{index}.applescript"
                self.assertEqual(exported.read_text(encoding="utf-8"), f"{block}\n")


if __name__ == "__main__":
    unittest.main()
