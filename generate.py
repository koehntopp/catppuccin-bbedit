#!/usr/bin/env python3
"""Generate Catppuccin color schemes for BBEdit.

Usage: generate.py [output dir]   (default: ./themes)
"""
import os
import plistlib
import sys

NAMES = ("rosewater flamingo pink mauve red maroon peach yellow green teal sky sapphire blue lavender "
         "text subtext1 subtext0 overlay2 overlay1 overlay0 surface2 surface1 surface0 base mantle crust").split()

FLAVORS = {
    "Latte": "dc8a78 dd7878 ea76cb 8839ef d20f39 e64553 fe640b df8e1d 40a02b 179299 04a5e5 209fb5 1e66f5 7287fd "
             "4c4f69 5c5f77 6c6f85 7c7f93 8c8fa1 9ca0b0 acb0be bcc0cc ccd0da eff1f5 e6e9ef dce0e8",
    "Frappe": "f2d5cf eebebe f4b8e4 ca9ee6 e78284 ea999c ef9f76 e5c890 a6d189 81c8be 99d1db 85c1dc 8caaee babbf1 "
              "c6d0f5 b5bfe2 a5adce 949cbb 838ba7 737994 626880 51576d 414559 303446 292c3c 232634",
    "Macchiato": "f4dbd6 f0c6c6 f5bde6 c6a0f6 ed8796 ee99a0 f5a97f eed49f a6da95 8bd5ca 91d7e3 7dc4e4 8aadf4 b7bdf8 "
                 "cad3f5 b8c0e0 a5adcb 939ab7 8087a2 6e738d 5b6078 494d64 363a4f 24273a 1e2030 181926",
    "Mocha": "f5e0dc f2cdcd f5c2e7 cba6f7 f38ba8 eba0ac fab387 f9e2af a6e3a1 94e2d5 89dceb 74c7ec 89b4fa b4befe "
             "cdd6f4 bac2de a6adc8 9399b2 7f849c 6c7086 585b70 45475a 313244 1e1e2e 181825 11111b",
}

# BBEdit key -> palette colour, or (colour, alpha). Lower-case keys get the com.barebones.bblm. prefix.
ROLES = {
    "BackgroundColor": "base",
    "InsertionPointLineHighlightColor": ("surface0", .6),
    "PrimaryHighlightColor": ("overlay2", .35),
    "SecondaryHighlightColor": ("overlay2", .2),
    "DifferenceHighlightColor": ("blue", .3),
    "SublineDifferenceHighlightColor": ("blue", .5),
    "InvisibleSpacesColor": "surface2",
    "InvisibleOthersColor": "red",
    "SpellingColor": "red",
    "PredictiveInputTextColor": "overlay1",
    "code": "text", "comment": "overlay2", "keyword": "mauve", "keyword-argument-name": "maroon",
    "string": "green", "heredoc-string": "green", "Pyth.triple-string": "green", "swift.triple-string": "green",
    "number": "peach", "variable": "text", "predefined-symbol": "red", "indexed-symbol": "blue",
    "preprocessor": "pink", "file-include": "pink", "Pyth.decorator": "peach", "regexp": "pink",
    "ruby.symbol": "flamingo", "syntax-error": "red",
    "perl.generic-string": "green", "perl.pre-generic-string": "green", "perl.outer-pod": "overlay2",
    "sgml-tag": "blue", "sgml-entity": "rosewater", "sgml-decl": "mauve", "sgml-cdata": "subtext0",
    "xml-pi": "pink", "xml-empty": "blue",
    "html.anchor": "sapphire", "html.image": "teal", "html.attribute-name": "yellow", "html.attribute-value": "green",
    "css.property": "blue", "css.vendor-property": "sapphire", "css.custom-property": "lavender",
    "css.color-spec": "peach",
    "grep.charclass": "yellow", "grep.escape-sequence": "pink", "grep.metachar": "mauve",
    "grep.metasequence": "pink", "grep.posix-name": "teal", "grep.repeat": "peach", "grep.repeat-data": "peach",
    "markdown.Citation": "lavender", "markdown.Emph": "maroon", "markdown.HorizontalRule": "overlay1",
    "markdown.ImageAltText": "lavender", "markdown.ImageId": "sapphire", "markdown.InlineCode": "green",
    "markdown.InlineLinkText": "blue", "markdown.Keyword": "red", "markdown.LinkDefId": "sapphire",
    "markdown.LinkDefTitle": "lavender", "markdown.LinkDefUrl": "rosewater", "markdown.ListItemMarker": "teal",
    "markdown.Pre": "green", "markdown.QuoteMarker": "overlay1", "markdown.QuotedContent": "subtext1",
    "TeX.math-string": "peach", "TeX.param-content": "blue", "TeX.verbatim": "green",
    "vhdl.comment-1": "overlay2", "vhdl.comment-2": "overlay1", "vhdl.comment-3": "overlay0",
    "verilog-hdl.comment-1": "overlay2", "verilog-hdl.comment-2": "overlay1", "verilog-hdl.comment-3": "overlay0",
    "verilog-hdl.wire-type": "yellow", "verilog-hdl.register-type": "peach",
    "verilog-hdl.input-type": "teal", "verilog-hdl.output-type": "sky",
}


def rgba(hex_, alpha=1.0):
    r, g, b = (int(hex_[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return f"rgba({r:.6f},{g:.6f},{b:.6f},{alpha})"


out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "themes")
os.makedirs(out, exist_ok=True)
for flavor, hexes in FLAVORS.items():
    colours = dict(zip(NAMES, hexes.split()))
    scheme = {"UseCustomHighlightColor": True}
    for key, role in ROLES.items():
        name, alpha = (role, 1.0) if isinstance(role, str) else role
        scheme[key if key[0].isupper() else "com.barebones.bblm." + key] = rgba(colours[name], alpha)
    path = os.path.join(out, f"Catppuccin {flavor}.bbColorScheme")
    with open(path, "wb") as f:
        plistlib.dump(scheme, f)
    print(path)
