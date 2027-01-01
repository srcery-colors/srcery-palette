# Dark/light comparison

Left: current `srcery.vim`; right: light iteration 08.

Identical source fixtures, Vim syntax IDs and font settings. Neovim dark capture is also retained. These are rendered syntax specimens, not editor screenshots or Tree-sitter parser runs.

![Previous and revised light palette](revision.png)

![Actual Neovim native popup and error UI grid](native-popup.png)

The native popup image is rendered from Neovim ext_linegrid events after calling complete(). Error red is identical on both sides. The light selected popup uses exact canonical bright green; that is a new explicit selection choice rather than the unchanged dark default.

![Python](python.png)

![Rust](rust.png)

![TypeScript](typescript.png)

![Markdown](markdown.png)

![UI](ui.png)

![Palette](palette.png)

| Group | Current dark FG | Dark ratio | Unchanged accent on parchment | Light FG | Light ratio |
|---|---|---:|---:|---|---:|
| Boolean | #FF5C8F | 6.45 | 2.43 | #8D002C | 8.05 |
| Character | #519F50 | 5.77 | 2.72 | #315F30 | 6.22 |
| Comment | #917E6B | 4.85 | 3.23 | #67523D | 6.13 |
| Conditional | #EF2F27 | 4.59 | 3.42 | #AC130D | 6.12 |
| Constant | #FF5C8F | 6.45 | 2.43 | #8D002C | 8.05 |
| Decorator | #FF8700 | 7.83 | 2.00 | #683700 | 8.18 |
| Define | #FF5F00 | 6.19 | 2.54 | #933700 | 6.27 |
| Delimiter | #917E6B | 4.85 | 3.23 | #67523D | 6.13 |
| Exception | #EF2F27 | 4.59 | 3.42 | #AC130D | 6.12 |
| Float | #FF5C8F | 6.45 | 2.43 | #8D002C | 8.05 |
| Function | #FBB829 | 10.77 | 1.46 | #6B4902 | 6.77 |
| Identifier | #68A8E4 | 7.46 | 2.10 | #154573 | 8.20 |
| Include | #F75341 | 5.63 | 2.79 | #8B1306 | 7.96 |
| Keyword | #EF2F27 | 4.59 | 3.42 | #AC130D | 6.12 |
| Label | #C5B088 | 8.93 | 1.76 | #614F2F | 6.55 |
| Member | #68A8E4 | 7.46 | 2.10 | #154573 | 8.20 |
| Number | #FF5C8F | 6.45 | 2.43 | #8D002C | 8.05 |
| Operator | #C5B088 | 8.93 | 1.76 | #614F2F | 6.55 |
| PreCondit | #0AAEB3 | 6.93 | 2.26 | #055D60 | 6.37 |
| PreProc | #0AAEB3 | 6.93 | 2.26 | #055D60 | 6.37 |
| Repeat | #FBB829 | 10.77 | 1.46 | #6B4902 | 6.77 |
| Special | #2C78BF | 4.08 | 3.84 | #21598E | 6.06 |
| SpecialChar | #FBB829 | 10.77 | 1.46 | #6B4902 | 6.77 |
| SpecialComment | #2BE4D0 | 11.78 | 1.33 | #094842 | 8.66 |
| Statement | #EF2F27 | 4.59 | 3.42 | #AC130D | 6.12 |
| StorageClass | #68A8E4 | 7.46 | 2.10 | #154573 | 8.20 |
| String | #98BC37 | 8.61 | 1.82 | #3A4715 | 8.35 |
| Structure | #0AAEB3 | 6.93 | 2.26 | #055D60 | 6.37 |
| Tag | #2C78BF | 4.08 | 3.84 | #21598E | 6.06 |
| Todo | #FF8700 | 7.83 | 2.00 | #683700 | 8.18 |
| Type | #68A8E4 | 7.46 | 2.10 | #154573 | 8.20 |
| Typedef | #E02C6D | 4.27 | 3.68 | #A7194C | 6.05 |
| Variable | #FCE8C3 | 15.69 | 1.00 | #121110 | 15.69 |
