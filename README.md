# markdown-mistune
Uses the Mistune library to render Markdown within Lanyon

Converts `.md` and `.markdown` files to HTML. To use it, add it to your site's
`_config.yml`:

```yaml
plugins:
  - https://github.com/lanyonssg/markdown-mistune.git
```

`about.md` is served at `/about/`, and `docs/index.md` at `/docs/`. Lanyon's
`prettify_extensions` setting can change that to `/about.html`. Liquid runs before the conversion, and the page's layout is applied
after it.

It supports CommonMark, plus tables, strikethrough, footnotes, task lists and
definition lists. HTML in a Markdown file is kept as it is.

Headings get an `id` made from their text in kebab case, so `## What's new in
1.2?` can be linked to as `#whats-new-in-1-2`. If a page repeats a heading, the
second one ends in `-1`. The
[heading-ids](https://github.com/lanyonssg/heading-ids) plugin uses the same
rule for headings written in HTML and in layouts.

## Files without front matter

Like every other file, Markdown is only converted if it starts with front matter,
which can be empty:

```markdown
---
---
Hello
```

A file without it is copied to your site as it is. To convert those too, for
example for a folder of notes from Obsidian, add this to `_config.yml`:

```yaml
markdown-mistune:
  require_front_matter: false
```

Lanyon 0.0.5 and older always convert them.

## Not supported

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
