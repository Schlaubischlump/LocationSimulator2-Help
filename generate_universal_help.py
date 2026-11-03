#!/usr/bin/env python3
"""Build AppleUniversalHelp's indexed .help format from the Markdown source tree."""

from __future__ import annotations

import argparse
import html
import json
import posixpath
import re
import shutil
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Callable
from urllib.parse import quote, unquote, urlsplit


APPLESCRIPT_KEYWORDS = {
    "and",
    "application",
    "as",
    "by",
    "considering",
    "contains",
    "continue",
    "does",
    "else",
    "end",
    "equal",
    "error",
    "every",
    "exit",
    "first",
    "from",
    "get",
    "greater",
    "if",
    "ignoring",
    "in",
    "is",
    "less",
    "me",
    "my",
    "not",
    "of",
    "on",
    "or",
    "property",
    "repeat",
    "return",
    "script",
    "second",
    "set",
    "some",
    "tell",
    "then",
    "third",
    "through",
    "timeout",
    "to",
    "try",
    "until",
    "where",
    "whose",
    "while",
    "with",
    "without",
}

APPLESCRIPT_COMMANDS = {
    "calculate",
    "clear",
    "close",
    "configure",
    "count",
    "delay",
    "focus",
    "launch",
    "load",
    "log",
    "open",
    "pair",
    "pause",
    "play",
    "quit",
    "read",
    "relocate",
    "reset",
    "start",
    "step",
    "stop",
    "store",
    "zoom",
}

APPLESCRIPT_CONSTANTS = {
    "cycle",
    "drive",
    "false",
    "focus",
    "heading",
    "hybrid",
    "idle",
    "kilometres",
    "natural",
    "paused",
    "physical",
    "playing",
    "route",
    "system",
    "true",
    "walk",
}

APPLESCRIPT_ACTION_LABELS = {
    "de": "In die Zwischenablage kopieren",
    "en": "Copy to Clipboard",
}


class HelpBuildError(Exception):
    """A source error that should stop help generation."""


@dataclass(frozen=True)
class Presentation:
    classes: tuple[str, ...] = ()
    eyebrow: str | None = None

    def inheriting(self, parent: "Presentation") -> "Presentation":
        classes = tuple(dict.fromkeys((*parent.classes, *self.classes)))
        return Presentation(classes=classes, eyebrow=self.eyebrow or parent.eyebrow)


@dataclass(frozen=True)
class Page:
    source: Path
    output_path: str
    metadata: dict[str, list[str]]
    order: int
    presentation: Presentation
    body: str

    @property
    def title(self) -> str:
        return self.metadata["title"][0]


@dataclass(frozen=True)
class Section:
    source: Path
    output_path: str
    title: str
    order: int
    presentation: Presentation
    pages: tuple[Page, ...]


@dataclass(frozen=True)
class HelpLocalization:
    identifier: str
    source_root: Path
    root_pages: tuple[Page, ...]
    sections: tuple[Section, ...]

    @property
    def page_paths(self) -> set[str]:
        return {
            *(page.output_path for page in self.root_pages),
            *(page.output_path for section in self.sections for page in section.pages),
        }

    @property
    def structure(self) -> tuple[tuple[str, ...], tuple[tuple[str, tuple[str, ...]], ...]]:
        root_entries = [
            *((page.order, page.source.name.casefold(), page.output_path) for page in self.root_pages),
            *((section.order, section.source.name.casefold(), section.output_path) for section in self.sections),
        ]
        return (
            tuple(path for _, _, path in sorted(root_entries)),
            tuple(
                (section.output_path, tuple(page.output_path for page in section.pages))
                for section in self.sections
            ),
        )


def read_json_markdown(path: Path) -> tuple[dict[str, object], str]:
    """Read a Markdown file with a required, dependency-free JSON header."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---json":
        raise HelpBuildError(f"{path}:1: expected a JSON header starting with ---json")

    try:
        end_index = next(index for index, line in enumerate(lines[1:], 1) if line.strip() == "---")
    except StopIteration as error:
        raise HelpBuildError(f"{path}: missing the closing --- for the JSON header") from error

    header = "\n".join(lines[1:end_index])
    try:
        metadata = json.loads(header)
    except json.JSONDecodeError as error:
        raise HelpBuildError(
            f"{path}:{error.lineno + 1}:{error.colno}: invalid JSON: {error.msg}"
        ) from error
    if not isinstance(metadata, dict):
        raise HelpBuildError(f"{path}:2: the JSON header must contain an object")
    return metadata, "\n".join(lines[end_index + 1 :]).strip()


def object_value(container: dict[str, object], key: str, path: Path) -> dict[str, object]:
    value = container.get(key, {})
    if not isinstance(value, dict):
        raise HelpBuildError(f"{path}: '{key}' must be a JSON object")
    return value


def navigation_order(container: dict[str, object], path: Path) -> int:
    navigation = object_value(container, "navigation", path)
    order = navigation.get("order", 1000)
    if isinstance(order, bool) or not isinstance(order, int):
        raise HelpBuildError(f"{path}: 'navigation.order' must be an integer")
    return order


def presentation_value(container: dict[str, object], path: Path) -> Presentation:
    presentation = object_value(container, "presentation", path)
    classes = presentation.get("classes", [])
    eyebrow = presentation.get("eyebrow")
    if not isinstance(classes, list) or not all(isinstance(value, str) and value for value in classes):
        raise HelpBuildError(f"{path}: 'presentation.classes' must be an array of strings")
    for class_name in classes:
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_-]*", class_name):
            raise HelpBuildError(f"{path}: invalid CSS class name '{class_name}'")
    if eyebrow is not None and (not isinstance(eyebrow, str) or not eyebrow.strip()):
        raise HelpBuildError(f"{path}: 'presentation.eyebrow' must be a non-empty string")
    return Presentation(tuple(classes), eyebrow.strip() if isinstance(eyebrow, str) else None)


def page_metadata(container: dict[str, object], path: Path) -> dict[str, list[str]]:
    metadata = object_value(container, "metadata", path)
    unexpected = set(metadata) - {"title", "summary", "tags"}
    if unexpected:
        raise HelpBuildError(f"{path}: unsupported page metadata: {', '.join(sorted(unexpected))}")

    validated: dict[str, list[str]] = {}
    for key in ("title", "summary"):
        value = metadata.get(key)
        if not isinstance(value, list) or len(value) != 1 or not isinstance(value[0], str) or not value[0].strip():
            raise HelpBuildError(f"{path}: 'metadata.{key}' must contain exactly one non-empty string")
        validated[key] = [value[0].strip()]

    tags = metadata.get("tags")
    if not isinstance(tags, list) or not all(isinstance(tag, str) and tag.strip() for tag in tags):
        raise HelpBuildError(f"{path}: 'metadata.tags' must be an array of non-empty strings")
    validated["tags"] = list(dict.fromkeys(tag.strip() for tag in tags))
    return validated


def parse_page(path: Path, locale_root: Path, inherited: Presentation | None = None) -> Page:
    header, body = read_json_markdown(path)
    allowed = {"metadata", "navigation", "presentation"}
    unexpected = set(header) - allowed
    if unexpected:
        raise HelpBuildError(f"{path}: unsupported page fields: {', '.join(sorted(unexpected))}")
    if not body:
        raise HelpBuildError(f"{path}: page body must not be empty")
    presentation = presentation_value(header, path)
    if inherited is not None:
        presentation = presentation.inheriting(inherited)
    return Page(
        source=path,
        output_path=path.relative_to(locale_root).with_suffix(".html").as_posix(),
        metadata=page_metadata(header, path),
        order=navigation_order(header, path),
        presentation=presentation,
        body=body,
    )


def parse_section(path: Path, locale_root: Path) -> Section:
    header, body = read_json_markdown(path / "_section.md")
    allowed = {"title", "navigation", "presentation"}
    unexpected = set(header) - allowed
    if unexpected:
        raise HelpBuildError(f"{path / '_section.md'}: unsupported section fields: {', '.join(sorted(unexpected))}")
    title = header.get("title")
    if not isinstance(title, str) or not title.strip():
        raise HelpBuildError(f"{path / '_section.md'}: 'title' must be a non-empty string")
    if body:
        raise HelpBuildError(f"{path / '_section.md'}: section metadata files cannot have a body")
    presentation = presentation_value(header, path / "_section.md")
    pages = tuple(
        sorted(
            (
                parse_page(page_path, locale_root, presentation)
                for page_path in path.glob("*.md")
                if page_path.name != "_section.md"
            ),
            key=lambda page: (page.order, page.source.name.casefold()),
        )
    )
    if not pages:
        raise HelpBuildError(f"{path}: section does not contain any Markdown pages")
    return Section(
        source=path,
        output_path=path.relative_to(locale_root).as_posix(),
        title=title.strip(),
        order=navigation_order(header, path / "_section.md"),
        presentation=presentation,
        pages=pages,
    )


def discover_localization(locale_root: Path) -> HelpLocalization:
    identifier = locale_root.name.removesuffix(".lproj")
    if not re.fullmatch(r"[A-Za-z]{2,3}(?:-[A-Za-z0-9]+)*", identifier):
        raise HelpBuildError(
            f"{locale_root}: localization directories must use language identifiers such as en.lproj or de.lproj"
        )

    root_pages = tuple(
        sorted(
            (parse_page(path, locale_root) for path in locale_root.glob("*.md")),
            key=lambda page: (page.order, page.source.name.casefold()),
        )
    )
    sections: list[Section] = []
    for directory in sorted((path for path in locale_root.iterdir() if path.is_dir()), key=lambda path: path.name.casefold()):
        markdown_files = [path for path in directory.rglob("*.md")]
        descriptor = directory / "_section.md"
        if descriptor.exists():
            nested = [path for path in markdown_files if path.parent != directory]
            if nested:
                raise HelpBuildError(
                    f"{nested[0]}: nested help sections are not supported; place pages directly in {directory}"
                )
            sections.append(parse_section(directory, locale_root))
        elif markdown_files:
            raise HelpBuildError(f"{directory}: add _section.md to make this directory a help section")

    sections.sort(key=lambda section: (section.order, section.source.name.casefold()))
    if not root_pages and not sections:
        raise HelpBuildError(f"{locale_root}: no help pages found")
    return HelpLocalization(identifier, locale_root, root_pages, tuple(sections))


def inline_markdown(text: str) -> str:
    placeholders: list[str] = []

    def hold(value: str) -> str:
        placeholders.append(value)
        return f"\x00{len(placeholders) - 1}\x00"

    text = re.sub(r"`([^`]+)`", lambda m: hold(f"<code>{html.escape(m.group(1))}</code>"), text)
    text = re.sub(r"!\[([^]]*)\]\(([^)]+)\)", lambda m: hold(f'<img src="{html.escape(m.group(2), quote=True)}" alt="{html.escape(m.group(1), quote=True)}">'), text)
    text = re.sub(r"\[([^]]+)\]\(([^)]+)\)", lambda m: hold(f'<a href="{html.escape(m.group(2), quote=True)}">{html.escape(m.group(1))}</a>'), text)
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    for index, value in enumerate(placeholders):
        text = text.replace(f"\x00{index}\x00", value)
    return text


def highlight_applescript(source: str) -> str:
    """Return escaped AppleScript with lightweight, dependency-free highlighting."""
    output: list[str] = []
    index = 0
    length = len(source)

    def span(kind: str, value: str) -> None:
        output.append(f'<span class="syntax-{kind}">{html.escape(value)}</span>')

    while index < length:
        if source.startswith("--", index):
            end = source.find("\n", index)
            if end == -1:
                end = length
            span("comment", source[index:end])
            index = end
            continue

        if source.startswith("(*", index):
            depth = 1
            end = index + 2
            while end < length and depth:
                if source.startswith("(*", end):
                    depth += 1
                    end += 2
                elif source.startswith("*)", end):
                    depth -= 1
                    end += 2
                else:
                    end += 1
            span("comment", source[index:end])
            index = end
            continue

        character = source[index]
        if character == '"':
            end = index + 1
            while end < length:
                if source[end] == "\\" and end + 1 < length:
                    end += 2
                elif source[end] == '"':
                    end += 1
                    break
                else:
                    end += 1
            span("string", source[index:end])
            index = end
            continue

        if character == "|":
            end = source.find("|", index + 1)
            end = length if end == -1 else end + 1
            span("identifier", source[index:end])
            index = end
            continue

        number = re.match(r"\d+(?:\.\d+)?(?:e[+-]?\d+)?", source[index:], re.IGNORECASE)
        if number:
            value = number.group(0)
            span("number", value)
            index += len(value)
            continue

        word = re.match(r"[A-Za-z][A-Za-z0-9_]*", source[index:])
        if word:
            value = word.group(0)
            normalized = value.lower()
            if normalized in APPLESCRIPT_KEYWORDS:
                span("keyword", value)
            elif normalized in APPLESCRIPT_COMMANDS:
                span("command", value)
            elif normalized in APPLESCRIPT_CONSTANTS:
                span("constant", value)
            else:
                output.append(html.escape(value))
            index += len(value)
            continue

        output.append(html.escape(character))
        index += 1

    return "".join(output)


def render_code_block(
    source: str,
    language: str | None,
    action_href: str | None = None,
    action_label: str | None = None,
) -> str:
    normalized_language = (language or "").lower()
    if normalized_language in {"applescript", "apple-script"}:
        rendered = highlight_applescript(source)
        label = "AppleScript"
        language_class = "language-applescript"
    else:
        rendered = html.escape(source)
        label = language.upper() if language else "Code"
        language_class = ""

    class_attribute = f' class="{language_class}"' if language_class else ""
    action = ""
    if action_href and action_label:
        action = (
            f'<a class="code-sample__action" href="{html.escape(action_href, quote=True)}">'
            f'{html.escape(action_label)}</a>'
        )
    return (
        f'<div class="code-sample"><div class="code-sample__header">'
        f'<span>{html.escape(label)}</span>{action}</div>'
        f'<pre><code{class_attribute}>{rendered}</code></pre></div>'
    )


def markdown_to_html(
    source: str,
    title: str,
    language: str,
    eyebrow: str | None = None,
    page_classes: list[str] | None = None,
    apple_script_action: Callable[[str], str] | None = None,
) -> str:
    output: list[str] = []
    paragraph: list[str] = []
    in_code = False
    code: list[str] = []
    code_language: str | None = None
    list_kind: str | None = None

    def flush_paragraph() -> None:
        if paragraph:
            output.append(f"<p>{inline_markdown(' '.join(paragraph))}</p>")
            paragraph.clear()

    def close_list() -> None:
        nonlocal list_kind
        if list_kind:
            output.append(f"</{list_kind}>")
            list_kind = None

    for line in source.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            flush_paragraph()
            close_list()
            if in_code:
                code_source = "\n".join(code)
                normalized_language = (code_language or "").lower()
                action_href = None
                if normalized_language in {"applescript", "apple-script"} and apple_script_action:
                    action_href = apple_script_action(code_source)
                output.append(
                    render_code_block(
                        code_source,
                        code_language,
                        action_href,
                        APPLESCRIPT_ACTION_LABELS.get(language, APPLESCRIPT_ACTION_LABELS["en"]),
                    )
                )
                code.clear()
                code_language = None
            else:
                code_language = stripped[3:].strip() or None
            in_code = not in_code
            continue
        if in_code:
            code.append(line)
            continue
        if not stripped:
            flush_paragraph()
            close_list()
            continue
        heading = re.match(r"^(#{1,6})\s+(.+)$", stripped)
        if heading:
            flush_paragraph()
            close_list()
            level = len(heading.group(1))
            output.append(f"<h{level}>{inline_markdown(heading.group(2))}</h{level}>")
            continue
        if stripped in {"---", "***"}:
            flush_paragraph()
            close_list()
            output.append("<hr>")
            continue
        if stripped.startswith("> "):
            flush_paragraph()
            close_list()
            output.append(f"<blockquote><p>{inline_markdown(stripped[2:])}</p></blockquote>")
            continue
        list_match = re.match(r"^([-*]|\d+\.)\s+(.+)$", stripped)
        if list_match:
            flush_paragraph()
            desired = "ol" if list_match.group(1)[0].isdigit() else "ul"
            if list_kind != desired:
                close_list()
                output.append(f"<{desired}>")
                list_kind = desired
            output.append(f"<li>{inline_markdown(list_match.group(2))}</li>")
            continue
        if stripped.startswith("<"):
            flush_paragraph()
            close_list()
            output.append(line)
            continue
        paragraph.append(stripped)

    flush_paragraph()
    close_list()
    if code:
        output.append(render_code_block("\n".join(code), code_language))
    body = "\n".join(output)
    class_attribute = ""
    if page_classes:
        class_attribute = f' class="{html.escape(" ".join(page_classes), quote=True)}"'
    eyebrow_html = ""
    if eyebrow:
        eyebrow_html = f'<div class="help-eyebrow">{html.escape(eyebrow)}</div>'
    return f'''<!doctype html>
<html lang="{html.escape(language, quote=True)}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><link rel="stylesheet" href="helpbundle://styles.css"></head>
<body{class_attribute}><main>{eyebrow_html}<h1>{html.escape(title)}</h1>{body}</main></body></html>'''


def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


def copy_assets(source_root: Path, destination: Path) -> None:
    for path in source_root.rglob("*"):
        if (
            path.is_file()
            and path.name != ".DS_Store"
            and path.suffix.lower() not in {".md", ".strings"}
        ):
            target = destination / path.relative_to(source_root)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, target)


def render_page(page: Page, locale: str, destination: Path) -> None:
    target = destination / page.output_path
    target.parent.mkdir(parents=True, exist_ok=True)
    script_index = 0

    def write_apple_script(source: str) -> str:
        nonlocal script_index
        script_index += 1
        resource_path = (
            Path(page.output_path).parent
            / "scripts"
            / f"{Path(page.output_path).stem}-{script_index}.applescript"
        )
        script_target = destination / resource_path
        script_target.parent.mkdir(parents=True, exist_ok=True)
        script_target.write_text(f"{source}\n", encoding="utf-8")
        resource = quote(resource_path.as_posix(), safe="")
        return f"locationsimulator://copy-applescript?resource={resource}"

    target.write_text(
        markdown_to_html(
            page.body,
            page.title,
            locale,
            eyebrow=page.presentation.eyebrow,
            page_classes=["help-topic", *page.presentation.classes],
            apple_script_action=write_apple_script,
        ),
        encoding="utf-8",
    )
    write_json(target.with_suffix(target.suffix + ".json"), page.metadata)


def render_localization(
    localization: HelpLocalization,
    destination: Path,
    fallback_assets: Path,
    stylesheet: Path,
) -> None:
    destination.mkdir(parents=True)
    copy_assets(fallback_assets, destination)
    if localization.source_root != fallback_assets:
        copy_assets(localization.source_root, destination)

    root_entries: list[tuple[int, str, str]] = []
    for page in localization.root_pages:
        render_page(page, localization.identifier, destination)
        root_entries.append((page.order, page.source.name.casefold(), page.output_path))

    for section in localization.sections:
        section_path = destination / section.output_path
        section_path.mkdir(parents=True, exist_ok=True)
        for page in section.pages:
            render_page(page, localization.identifier, destination)
        write_json(section_path / "index.json", [Path(page.output_path).name for page in section.pages])
        write_json(section_path / "title.json", section.title)
        root_entries.append((section.order, section.source.name.casefold(), section.output_path))

    write_json(destination / "index.json", [entry for _, _, entry in sorted(root_entries)])
    shutil.copy2(stylesheet, destination / "styles.css")


def source_asset_paths(*source_roots: Path) -> set[str]:
    paths: set[str] = set()
    for source_root in source_roots:
        for path in source_root.rglob("*"):
            if path.is_file() and path.name != ".DS_Store" and path.suffix.lower() not in {".md", ".strings"}:
                paths.add(path.relative_to(source_root).as_posix())
    return paths


def page_references(page: Page) -> set[str]:
    references = set(re.findall(r"!?\[[^]]*\]\(([^)\s]+)(?:\s+[^)]*)?\)", page.body))
    references.update(re.findall(r"(?:href|src)=[\"']([^\"']+)[\"']", page.body, flags=re.IGNORECASE))
    return references


def validate_references(localization: HelpLocalization, fallback_assets: Path) -> None:
    asset_paths = source_asset_paths(fallback_assets, localization.source_root)
    page_paths = localization.page_paths
    pages = [*localization.root_pages, *(page for section in localization.sections for page in section.pages)]
    for page in pages:
        base_path = posixpath.dirname(page.output_path)
        for reference in page_references(page):
            parsed = urlsplit(reference)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            relative_path = unquote(parsed.path)
            if relative_path.startswith("/"):
                candidate = posixpath.normpath(relative_path.lstrip("/"))
            else:
                candidate = posixpath.normpath(posixpath.join(base_path, relative_path))
            if candidate == ".." or candidate.startswith("../"):
                raise HelpBuildError(f"{page.source}: reference leaves the help bundle: {reference}")
            if candidate.endswith(".html"):
                if candidate not in page_paths:
                    raise HelpBuildError(f"{page.source}: broken page link: {reference}")
            elif candidate not in asset_paths:
                raise HelpBuildError(f"{page.source}: missing referenced asset: {reference}")


def validate_localizations(localizations: list[HelpLocalization], development_locale: str) -> HelpLocalization:
    by_identifier = {localization.identifier: localization for localization in localizations}
    development = by_identifier.get(development_locale)
    if development is None:
        raise HelpBuildError(f"missing development localization: {development_locale}.lproj")
    for localization in localizations:
        if localization.structure != development.structure:
            raise HelpBuildError(
                f"{localization.source_root}: navigation structure or ordering does not match "
                f"{development.source_root}"
            )
        validate_references(localization, development.source_root)
    return development


def build_localizations(
    source_root: Path,
    output_root: Path,
    development_locale: str = "en",
    validate_only: bool = False,
) -> list[HelpLocalization]:
    locale_roots = sorted(source_root.glob("*.lproj"), key=lambda path: path.name.casefold())
    if not locale_roots:
        raise HelpBuildError(f"{source_root}: no *.lproj help source directories found")
    localizations = [discover_localization(path) for path in locale_roots]
    development = validate_localizations(localizations, development_locale)
    if validate_only:
        return localizations

    output_root.mkdir(parents=True, exist_ok=True)
    stylesheet = Path(__file__).with_name("styles.css")
    if not stylesheet.is_file():
        raise HelpBuildError(f"missing stylesheet: {stylesheet}")

    with tempfile.TemporaryDirectory(prefix=".help-build-", dir=output_root) as temporary_directory:
        staging_root = Path(temporary_directory)
        for localization in localizations:
            render_localization(
                localization,
                staging_root / f"{localization.identifier}.lproj" / "Help.help",
                development.source_root,
                stylesheet,
            )

        identifiers = {localization.identifier for localization in localizations}
        for existing in output_root.glob("*.lproj/Help.help"):
            if existing.parent.name.removesuffix(".lproj") not in identifiers:
                shutil.rmtree(existing)
        for localization in localizations:
            destination = output_root / f"{localization.identifier}.lproj" / "Help.help"
            if destination.exists():
                shutil.rmtree(destination)
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(
                str(staging_root / f"{localization.identifier}.lproj" / "Help.help"),
                destination,
            )

    legacy_destination = output_root / "Help.help"
    if legacy_destination.exists():
        shutil.rmtree(legacy_destination)
    return localizations


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, default=Path(__file__).parent)
    parser.add_argument("--output-root", type=Path, required=True)
    parser.add_argument("--development-locale", default="en")
    parser.add_argument("--validate-only", action="store_true")
    arguments = parser.parse_args()
    try:
        built_localizations = build_localizations(
            arguments.source_root,
            arguments.output_root,
            arguments.development_locale,
            arguments.validate_only,
        )
    except HelpBuildError as error:
        raise SystemExit(f"error: {error}") from error
    action = "Validated" if arguments.validate_only else "Built"
    print(f"{action} help localizations: {', '.join(item.identifier for item in built_localizations)}")
