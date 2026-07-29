#!/usr/bin/env python3
"""Build AppleUniversalHelp's indexed .help format from the Markdown source tree."""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
from pathlib import Path


def split_front_matter(source: str) -> tuple[dict[str, object], str]:
    if not source.startswith("---"):
        return {}, source
    _, header, body = source.split("---", 2)
    metadata: dict[str, object] = {}
    for line in header.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        value = value.strip()
        if value.isdigit():
            metadata[key.strip()] = int(value)
        else:
            metadata[key.strip()] = value.strip('"')
    return metadata, body.strip()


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


def markdown_to_html(source: str, title: str) -> str:
    output: list[str] = []
    paragraph: list[str] = []
    in_code = False
    code: list[str] = []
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
                output.append("<pre><code>" + html.escape("\n".join(code)) + "</code></pre>")
                code.clear()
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
        output.append("<pre><code>" + html.escape("\n".join(code)) + "</code></pre>")
    body = "\n".join(output)
    return f'''<!doctype html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><link rel="stylesheet" href="helpbundle://styles.css"></head>
<body><main><h1>{html.escape(title)}</h1>{body}</main></body></html>'''


def build(source_root: Path, destination: Path) -> None:
    if destination.exists():
        shutil.rmtree(destination)
    destination.mkdir(parents=True)

    pages: list[tuple[Path, dict[str, object], str]] = []
    for path in source_root.rglob("*.md"):
        metadata, body = split_front_matter(path.read_text(encoding="utf-8"))
        pages.append((path, metadata, body))

    root_items: list[tuple[int, str]] = []
    sections: dict[Path, list[tuple[int, str]]] = {}
    for source, metadata, body in pages:
        relative = source.relative_to(source_root).with_suffix(".html")
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        title = str(metadata.get("title", source.stem.replace("-", " ").title()))
        target.write_text(markdown_to_html(body, title), encoding="utf-8")
        summary = re.sub(r"<[^>]+>", " ", body)
        summary = re.sub(r"\s+", " ", summary).strip()[:240]
        tags = sorted(set(re.findall(r"[A-Za-z][A-Za-z0-9-]{2,}", title + " " + summary)))
        target.with_suffix(target.suffix + ".json").write_text(
            json.dumps({"title": [title], "summary": [summary], "tags": tags}, ensure_ascii=False), encoding="utf-8"
        )
        order = int(metadata.get("order", 0))
        if relative.parent == Path("."):
            root_items.append((order, relative.name))
        else:
            sections.setdefault(relative.parent, []).append((order, relative.name))
            section_title = str(metadata.get("group", title))
            (destination / relative.parent / "title.json").write_text(
                json.dumps(section_title, ensure_ascii=False), encoding="utf-8"
            )

    for section, entries in sections.items():
        section_path = destination / section
        (section_path / "index.json").write_text(
            json.dumps([name for _, name in sorted(entries)]), encoding="utf-8"
        )
        section_order_match = re.search(r"order-(\d+)", str(section))
        section_order = int(section_order_match.group(1)) if section_order_match else 999
        root_items.append((section_order, str(section)))

    (destination / "index.json").write_text(
        json.dumps([name for _, name in sorted(root_items)]), encoding="utf-8"
    )
    for path in source_root.rglob("*"):
        if path.is_file() and path.suffix.lower() not in {".md", ".strings"}:
            target = destination / path.relative_to(source_root)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, target)
    shutil.copy2(Path(__file__).with_name("styles.css"), destination / "styles.css")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=Path(__file__).parent / "_English.lproj")
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args()
    build(arguments.source, arguments.output)
