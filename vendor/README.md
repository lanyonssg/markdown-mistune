# Vendored libraries

`mistune/` is [mistune](https://github.com/lepture/mistune) 3.4.0, under the
BSD-3-Clause license in `mistune/LICENSE`. It is copied here because the
compiled Lanyon binary can't install packages.

Changes from the released version:

- `plugins/__init__.py`: `import_plugin` finds mistune's own plugins relative
  to this copy, instead of as the top-level `mistune` package.
- `__main__.py` is removed. It is mistune's command line, unused here.
