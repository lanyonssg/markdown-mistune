# markdown-mistune
Uses the Mistune library to render Markdown within Lanyon

Converts `.md` and `.markdown` files to HTML. To use it, add it to your site's
`_config.yml`:

```yaml
plugins:
  - https://github.com/lanyonssg/markdown-mistune.git
```

`about.md` is written as `about.html`, and `docs/index.md` is served at
`/docs/`. Liquid runs before the conversion, and the page's layout is applied
after it.

It supports CommonMark, plus tables, strikethrough, footnotes, task lists and
definition lists. Headings get an `id` made from their text, so `## Getting
started` can be linked to as `#getting-started`. HTML in a Markdown file is
kept as it is.

Kramdown's `{: .class }` attributes, which Jekyll supports, don't work.

## Using a different Markdown engine

Lanyon uses the last converter registered for a file type. To replace this
one, register your own in your site's `_plugins/`:

```python
def register(lanyon):
    lanyon.file_type(".md", to_html, output=".html")
```

To add syntax instead of replacing the engine, register a `.md` handler
without `output`. It runs before the conversion.
