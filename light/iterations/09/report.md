# Srcery Light — iteration 09

Review-only candidate. No commits. Syntax families and links are preserved. Dedicated canonical UI surfaces separate Error/PmenuSel backgrounds from contrast-adjusted syntax foregrounds. PmenuSel uses an explicit pair; other inverse attributes are retained.

Background: `#FCE8C3`. Text target: 4.5:1 (WCAG AA); indicators/decorations: 3:1.

Accent hue and saturation are derived from canonical RGB, varying HSL lightness only. Strong variants use a darker contrast target. Warm neutrals and diff surfaces are role adaptations. Hex quantization can cause small hue drift.

Both editors loaded the theme, checked palette mappings, switched dark → light → dark, exercised options and overrides, and parsed Python, Rust, TypeScript and Markdown fixtures.

GUI failures: 0; xterm fallback failures: 0. All ratios are evaluated unrounded. GUI and fixed 256-color results are separate.

## Palette

| Entry | Canonical | Light | Role | Main BG | Worst relevant BG |
|---|---|---|---|---:|---:|
| black | #121110 | #FCE8C3 | surface | 1.00 | 1.00 |
| red | #EF2F27 | #AC130D | text | 6.12 | 4.89 |
| green | #519F50 | #315F30 | text | 6.22 | 4.97 |
| yellow | #FBB829 | #6B4902 | text | 6.77 | 5.41 |
| blue | #2C78BF | #21598E | text | 6.06 | 4.84 |
| magenta | #E02C6D | #A7194C | text | 6.05 | 4.84 |
| cyan | #0AAEB3 | #055D60 | text | 6.37 | 5.09 |
| white | #C5B088 | #614F2F | text | 6.55 | 5.23 |
| bright_black | #917E6B | #67523D | text | 6.13 | 4.90 |
| bright_red | #F75341 | #8B1306 | text | 7.96 | 6.37 |
| bright_green | #98BC37 | #3A4715 | text | 8.35 | 6.67 |
| bright_yellow | #FED06E | #563A01 | text | 8.73 | 6.98 |
| bright_blue | #68A8E4 | #154573 | text | 8.20 | 6.55 |
| bright_magenta | #FF5C8F | #8D002C | text | 8.05 | 6.44 |
| bright_cyan | #2BE4D0 | #094842 | text | 8.66 | 6.92 |
| bright_white | #FCE8C3 | #121110 | text | 15.69 | 12.54 |
| dark_green | #294229 | #E6EFE6 | surface | 1.02 | 1.00 |
| dark_red | #4F2321 | #F3E3E2 | surface | 1.03 | 1.00 |
| dark_blue | #1E5181 | #DEEBF7 | surface | 1.01 | 1.00 |
| dark_yellow | #433519 | #F4EEE1 | surface | 1.04 | 1.00 |
| dim_green | #2E5C2E | #E4F1E4 | surface | 1.03 | 1.00 |
| dim_red | #AF0000 | #FFD6D6 | surface | 1.10 | 1.00 |
| orange | #FF5F00 | #933700 | text | 6.27 | 5.01 |
| bright_orange | #FF8700 | #683700 | text | 8.18 | 6.54 |
| teal | #008080 | #004F50 | text | 7.82 | 6.25 |
| gray1 | #1C1B19 | #F0E0C4 | surface | 1.08 | 1.00 |
| gray2 | #262522 | #EDDBBB | surface | 1.13 | 1.00 |
| gray3 | #312F2C | #EAD5AF | surface | 1.19 | 1.00 |
| gray4 | #3B3935 | #E7D0A5 | surface | 1.25 | 1.00 |
| gray5 | #45433E | #E5CA9A | surface | 1.32 | 1.05 |
| gray6 | #504D47 | #897057 | indicator | 3.87 | 3.09 |
| hard_black | #0E0D0C | #FDEDCF | surface | 1.04 | 1.00 |
| error_red | #EF2F27 | #EF2F27 | surface | 3.42 | 2.73 |
| selection_green | #98BC37 | #98BC37 | surface | 1.82 | 1.46 |
| selection_tint | #FBB829 | #F3C768 | surface | 1.33 | 1.06 |
| selection_block | #917E6B | #7C6249 | surface | 4.72 | 3.77 |
| string_tint | #98BC37 | #D1E3A3 | surface | 1.15 | 1.01 |
| constant_tint | #FF5C8F | #FBCEDD | surface | 1.17 | 1.02 |
| comment_tint | #FED06E | #FBDD95 | surface | 1.10 | 1.00 |

## Mapping adjustments

Selected UI/error definitions differ from the dark reference. Error/ErrorMsg use canonical red surfaces and dark text; PmenuSel uses canonical bright green and dark text without inverse; border/cursor/pager fixes are retained. Syntax color families and links are unchanged.

## Below-target pairs and minimal recommendations

| Mode | Group / context | Foreground | Background | Ratio / target | Recommendation |
|---|---|---|---|---|---|
| — | No audited pairs below target | — | — | — | No further contrast adjustment recommended. |

## Scope and limits

Surface colors have no text target until used with a foreground. ANSI slots are exported in their existing order, but black is now a light surface; arbitrary terminal applications can require separate role choices. Plugin-specific custom colors are outside the default audit.

Syntax overlays use the inherited foreground, including reverse. Indicator pairs are measured against Normal; actual plugin/terminal rendering can supply other backgrounds. This is a pairwise contrast audit, not a claim of complete WCAG conformance.

Visual review is pending. See metadata.json for the exact corrections applied in this iteration.

## Canonical UI colors

Error/ErrorMsg use exact canonical red `#EF2F27` with dark text. PmenuSel uses exact canonical bright green `#98BC37` with dark text and no inverse attribute. This is an explicit new popup selection design, not the unchanged dark theme's default popup. Syntax foregrounds retain their existing families.
