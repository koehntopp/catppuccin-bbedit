# Catppuccin for BBEdit

[Catppuccin](https://github.com/catppuccin/catppuccin) color schemes for [BBEdit](https://www.barebones.com/products/bbedit/), in all four flavors:

- Latte (light)
- Frappé
- Macchiato
- Mocha

## Install

1. Copy the `.bbColorScheme` files from [`themes/`](themes) to
   `~/Library/Application Support/BBEdit/Color Schemes/`:

   ```bash
   cp themes/*.bbColorScheme ~/Library/Application\ Support/BBEdit/Color\ Schemes/
   ```

2. In BBEdit, open **Settings → Text Colors** and pick a Catppuccin flavor from the **Color Scheme** menu.
   Restart BBEdit if the schemes don't show up.

## Colors

The mapping follows the [Catppuccin style guide](https://github.com/catppuccin/catppuccin/blob/main/docs/style-guide.md):

| Element | Color |
| --- | --- |
| Background | base |
| Text | text |
| Comments | overlay2 |
| Keywords | mauve |
| Strings | green |
| Numbers | peach |
| Preprocessor, includes, regex | pink |
| Tags, CSS properties, links | blue |
| HTML attribute names | yellow |
| Errors, spelling, invisibles (other) | red |
| Selection | overlay2 at 35% |
| Current line | surface0 at 60% |

Markdown, TeX, Perl, Python, Ruby, grep, VHDL and Verilog elements have their own colors too; see `generate.py`.

## Build

The schemes are generated from the palette by `generate.py` (Python 3, no dependencies):

```bash
./generate.py              # writes to themes/
./generate.py ~/Library/Application\ Support/BBEdit/Color\ Schemes   # installs directly
```

Edit `ROLES` in `generate.py` to change which palette color an element uses.

## License

[MIT](LICENSE)
