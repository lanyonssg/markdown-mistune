"""Converts Markdown files to HTML with mistune (see vendor/README.md)."""
from html import unescape

from lanyon.builtin.text_case import kebab_case

from .vendor.mistune import create_markdown
from .vendor.mistune.core import BlockState
from .vendor.mistune.util import striptags


def register(lanyon):
    for extension in (".md", ".markdown"):
        lanyon.file_type(extension, to_html, output=".html")


def to_html(content, page, site):
    return _markdown(content)


def _add_heading_ids(md, state):
    """Give headings ids made from their text, so they can be linked to."""
    used = set()
    for token in state.tokens:
        if token["type"] != "heading" or token["attrs"].get("id"):
            continue
        # Render the heading first: "[Setup](/x)" should become "setup".
        links = {"ref_links": state.env.get("ref_links", {})}
        text = striptags(md.renderer(md.inline(token["text"], links), BlockState()))
        # The same rule as the heading-ids plugin, so that adding it changes nothing.
        base = kebab_case(unescape(text)) or "section"
        slug, n = base, 0
        while slug in used:
            n += 1
            slug = f"{base}-{n}"
        used.add(slug)
        token["attrs"]["id"] = slug


# escape=False: HTML written in a Markdown file is kept.
_markdown = create_markdown(
    escape=False,
    plugins=["table", "strikethrough", "footnotes", "task_lists", "def_list"],
)
_markdown.before_render_hooks.append(_add_heading_ids)
