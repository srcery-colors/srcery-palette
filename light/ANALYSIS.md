# Srcery Light: iteration 10, rationale and measured results

Iteration 08 keeps the `#FCE8C3` background and the exact canonical red and green UI fills from iteration 05. Since then the grays have been warmed to the page's hue, Visual selection has been softened, and the theme follows the current dark `srcery.vim`. The source of color identity remains `srcery-palette/palette.json`. All 226 explicit highlight links and all syntax palette relationships are preserved. Ten UI definitions differ from the dark reference. Iteration 09 adds optional syntax backgrounds, and iteration 10 colors only the underline of diagnostics. Neither changes the palette, so the comparison images from iteration 08 still apply.

These changes respond to three observations about iteration 05: the grays looked blue beside the parchment, Visual selection inverted every syntax color into a patchwork of dark blocks, and the documented `g:srcery_inverse` option had no effect in the light theme. Passing the contrast audit supports readability of the recorded pairs; it does not establish a subjective preference or universal visual distinguishability.

## Comparisons with the current dark implementation

The following examples use identical source fixtures, fonts and Vim syntax IDs. Left is current dark; right is iteration 08. These are HTML specimens from resolved editor attributes, not screenshots of a running editor. The separate popup capture is rendered from actual Neovim `ext_linegrid` events with its native completion popup enabled. The `revision.png` image compares iterations 05 and 08.

![Hue families: current dark and iteration 08](comparison/palette.png)

![Light palette in iterations 05 and 08](comparison/revision.png)

![Native Neovim completion popup and Error](comparison/native-popup.png)

![Python](comparison/python.png)

![Rust](comparison/rust.png)

![TypeScript](comparison/typescript.png)

![Markdown](comparison/markdown.png)

![UI, selection, search and diff contexts](comparison/ui.png)

## Why the background remains unchanged

The background has relative luminance 0.8235, versus 1.0000 for white. It is bright, but darkening it while holding accents constant lowers the contrast of dark text, and restoring the same target would darken the accents further.

A darker background can work as a separate visual direction, but it is not evidence that it would improve this candidate. The parchment stays fixed so that accent and surface changes can be judged on their own. No monitor measurements, ambient-light experiment or subjective reader study was performed, so there is no fact-based basis to claim that the background is universally too bright or comfortable.

## Hue identity and the generation rule

Canonical RGB is authoritative. The generator recomputes HSL from those channels rather than relying on rounded HSL metadata. For chromatic foregrounds it holds HSL hue and saturation fixed and changes lightness only, using binary search and checking the resulting eight-bit hex color. The hue constraint test verifies less than one degree of circular hue drift after quantization. HSL hue preservation is a reproducible technical constraint; it is not a claim that a darker yellow has the same perceived appearance as a bright yellow.

The ordinary accent contrast goal is `target + 0.05 + 1.5 × canonical relative luminance`. Bright accent roles receive an additional `1.4`. Teal also receives `1.4` to retain its deeper role relative to cyan. Gray6 keeps its separate 3.05 indicator goal. The solver finds the highest HSL lightness meeting that goal on every modeled syntax background, with canonical lightness as its upper bound.

These coefficients are explicit design choices, not WCAG requirements or values uniquely dictated by the source. They provide modest source-dependent spacing, a stronger distinction for bright roles on a light background, and headroom above the minimum. The canonical bright roles become deeper rather than lighter on parchment. This preserves separate semantic roles and hue identity, while changing the direction of their lightness hierarchy. The original identical-threshold strategy remains reproducible through the generator's flags and historical snapshots.

The deeper gray surfaces of iteration 06 lower the worst-case background, so every accent is slightly darker than in iteration 05. The rule and its coefficients are unchanged.

Diff tints use lightness `0.92` instead of `0.88`/`0.85`, with their canonical hues and saturations retained. The surface modifications are palette changes, not language highlighting redesigns.

| Accent | Canonical | Iteration 05 | Iteration 08 | Contrast on parchment |
|---|---|---|---|---:|
| red | #EF2F27 | #B7140E | #AC130D | 6.1231 |
| green | #519F50 | #346533 | #315F30 | 6.2166 |
| yellow | #FBB829 | #724F02 | #6B4902 | 6.7737 |
| blue | #2C78BF | #235F98 | #21598E | 6.0570 |
| magenta | #E02C6D | #B21A51 | #A7194C | 6.0522 |
| cyan | #0AAEB3 | #066366 | #055D60 | 6.3733 |
| orange | #FF5F00 | #9D3A00 | #933700 | 6.2681 |
| bright_red | #F75341 | #961406 | #8B1306 | 7.9641 |
| bright_green | #98BC37 | #3F4E17 | #3A4715 | 8.3506 |
| bright_yellow | #FED06E | #5D3F01 | #563A01 | 8.7290 |
| bright_blue | #68A8E4 | #164B7D | #154573 | 8.1991 |
| bright_magenta | #FF5C8F | #980030 | #8D002C | 8.0546 |
| bright_cyan | #2BE4D0 | #0A4F48 | #094842 | 8.6603 |
| bright_orange | #FF8700 | #703C00 | #683700 | 8.1822 |
| teal | #008080 | #005555 | #004F50 | 7.8191 |

## Warm grays

A gray that is less saturated than the page looks blue beside it. The gray1–gray5 surfaces therefore take the parchment's hue at 60% saturation and step down from it in contrast: 1.08, 1.13, 1.19, 1.25 and 1.31. In iteration 05 those steps were uneven, with gray1 and gray2 almost the same and gray3 to gray5 close together. Gray6 and bright_black are foregrounds; they keep the canonical bright_black hue with slightly more saturation. These ratios and saturations are design choices.

| Entry | Iteration 05 | Iteration 08 | 05 on parchment | 08 on parchment |
|---|---|---|---:|---:|
| gray1 | #E9E1D2 | #F0E0C4 | 1.0807 | 1.0808 |
| gray2 | #E7E1CE | #EDDBBB | 1.0878 | 1.1306 |
| gray3 | #E6DBCB | #EAD5AF | 1.1374 | 1.1937 |
| gray4 | #E4DBC8 | #E7D0A5 | 1.1444 | 1.2511 |
| gray5 | #E3DAC5 | #E5CA9A | 1.1569 | 1.3188 |
| gray6 | #807B72 | #897057 | 3.4981 | 3.8659 |
| bright_black | #67594C | #67523D | 5.6172 | 6.1276 |

The diff tints keep their own canonical hues, so the green ones still look cooler than the page.

## Measured accent separation

The table below measures contrast between two foreground colors, rather than their contrast against the background. It shows that the spacing introduced in iteration 05 is kept after the accents were darkened. There is no 3:1 or 4.5:1 requirement for arbitrary syntax colors to contrast against each other, and these values are not a color-difference metric or proof of accessibility for color-vision deficiencies.

| Pair | Iteration 05 | Iteration 08 |
|---|---:|---:|
| red / bright_red | 1.3002 | 1.3007 |
| green / bright_green | 1.3206 | 1.3433 |
| yellow / bright_yellow | 1.3022 | 1.2887 |
| blue / bright_blue | 1.3531 | 1.3537 |
| magenta / bright_magenta | 1.3288 | 1.3309 |
| cyan / bright_cyan | 1.3414 | 1.3588 |
| orange / bright_orange | 1.3013 | 1.3054 |
| cyan / teal | 1.2278 | 1.2269 |

The overview uses large solid swatches as well as labeled text and hex values, so small glyphs do not affect palette review. The light comparison uses the same parchment background and grid for both iterations. All primary, syntax and UI images were regenerated for iteration 08.

## Exact canonical Error and PmenuSel surfaces

`error_red` copies canonical `red` exactly: `#EF2F27`. Error and ErrorMsg both use it, although the current dark theme has since moved ErrorMsg to `dim_red`. They use canonical black `#121110` as their foreground. Their truecolor contrast is 4.5861:1. A contrast-adjusted syntax red can therefore remain a readable foreground without also changing the prominent Error fill. The dedicated `g:srcery_light_error_red` override exposes that distinction explicitly.

`selection_green` copies canonical `bright_green` exactly: `#98BC37`. PmenuSel uses `#121110` text at 8.6076:1, without inverse. This is a new explicit popup choice. The existing dark default popup selection is neutral cream, so the report does not describe green as an unchanged default mapping. The native capture shows the actual popup generated by `complete()`, rather than applying PmenuSel to unrelated syntax tokens.

The green fill against the unselected menu is only 1.6123:1 and does not independently reach the 3:1 state-cue target. A dark underline provides a selection-specific cue at 8.6076:1 against the fill. Its attributes and capture are validated. Removing underline or customizing these colors requires a new audit; the fill by itself remains a documented low-contrast relationship.

These surface entries are deliberate exceptions to ordinary syntax foreground adaptation. Exporting canonical red as syntax text on parchment would produce only 3.4214:1. Keeping exact UI fills and adapted text roles separate avoids a conflict between hue appearance and the stated foreground contrast target.

## Visual selection

With inverse on, which is the default, selected text is parchment on one brown block, `#7C6249`, at 4.7212:1. Syntax colors are not shown inside it. The dark theme instead inverts each syntax color.

With `g:srcery_inverse = 0` the selection is a gold tint, `#F3C768`, that keeps the syntax colors. It is as deep as it can be while every text color still reaches 4.5:1; the closest is magenta at 4.5661:1. The tint is only 1.3255:1 against the page, so it relies on hue more than lightness. The current match in mini.pick uses the same tint.

## Optional syntax backgrounds

With `g:srcery_light_syntax_background = 1`, strings, constants and comments get near-black text on a light background. Dark text colors have few distinct hues on parchment; a background can show the color while the text keeps high contrast. The option is off by default because long comments and docstrings become large colored blocks.

| Entry | Color | On parchment | #121110 text on it | 256-color slot |
|---|---|---:|---:|---:|
| string_tint | #D1E3A3 | 1.15 | 13.68 | 187 |
| constant_tint | #FBCEDD | 1.17 | 13.45 | 224 |
| comment_tint | #FBDD95 | 1.10 | 14.26 | 222 |

Escape sequences and TODO markers keep their text color on these backgrounds; the lowest is 5.9043:1 in truecolor and 4.5554:1 in 256 colors. The audit checks the definitions, and the editor tests check that both editors apply them.

Plain YAML values, unused code and some plugin interfaces borrow a syntax color without being a literal or comment, so they stay untinted. Selection and diff backgrounds replace the tints. The cursor line does too in Vim, but not in Neovim. Coverage follows each syntax file: Python's `True` and `None` are not tinted, for example, because Vim's Python syntax file links them to the function color.

## Options shared with the dark theme

`g:srcery_inverse`, `g:srcery_bold` and the other behavior options apply to both themes. A `g:srcery_light_*` value overrides one for the light theme only. Transparency, `g:srcery_background = 'NONE'`, is shared too; other dark background colors are ignored. Color overrides stay separate.

## Highlight relationships and necessary exceptions

The generated Vim implementation copies the current reference, changes palette values and namespaces, and preserves language links. The reference has 184 direct highlight calls: 174 are unchanged and ten UI calls differ. All 226 explicit links remain verbatim. Syntax families such as keywords, strings, functions and types keep their original entry assignments.

| Groups | Adjustment | Reason |
|---|---|---|
| Error, ErrorMsg | Dark text on dedicated canonical red | Preserve the red fill while meeting text contrast |
| PmenuSel | Dark text on dedicated canonical bright green, no inverse, underline | Keep exact green and provide a strong state cue |
| Visual | Parchment on brown, or a gold tint without inverse | Avoid inverting each syntax color on parchment |
| MiniPickMatchCurrent | Gold tint instead of gray5 | Make the current row visible |
| PmenuBorder, FloatBorder | bright_black foreground | Original gray3 is a light surface in this variant |
| TermCursorNC | bright_black foreground | Original gray1 is too faint for the inactive cursor |
| NvimPagerFG_black_BG_, NvimPagerFG_black_BG__bold | bright_white foreground | The black role now represents the light background |

Other inverse attributes are retained. Rainbow defaults use generated entries instead of hard-coded dark hex values. This does not constitute complete third-party plugin state isolation: global rainbow settings may keep existing user defaults. Separate airline, lightline, clap and lualine integrations are outside this initial reference.

## WCAG calculations, audit coverage and current failures

For each sRGB channel, the calculation uses `c / 12.92` for `c ≤ 0.04045`, otherwise `((c + 0.055) / 1.055)^2.4`. Relative luminance is `0.2126R + 0.7152G + 0.0722B`. Contrast is `(lighter + 0.05) / (darker + 0.05)`. Ratios are compared before display rounding. Reference tests cover black/white 21:1, identical colors 1:1, green on black, and colors immediately around the 4.5 threshold.

There are **3,470 recorded editor/context/mode pairs**, including both Vim and Neovim, truecolor and fixed xterm modes. Every text pair reaches 4.5:1; every audited indicator, decoration or state cue reaches 3:1. There are **zero below-target audited pairs**. Repeated editor/mode/context records are not 3,470 unique color combinations.

| Mode | Target | Minimum | Group / context | Pair |
|---|---:|---:|---|---|
| gui | 4.5 | 4.5661 | Typedef / selection_tint | #A7194C on #F3C768 |
| gui | 3 | 3.8659 | NonText / own background | #897057 on #FCE8C3 |
| cterm | 4.5 | 4.5287 | VisualNOS / own background | #FFD7AF on #626262 |
| cterm | 3 | 3.8986 | NonText / own background | #6C6C6C on #FFD7AF |

The audit resolves inherited Normal foregrounds/backgrounds and reverse attributes. It covers syntax on the main, gray1–gray4, diff and gold selection surfaces, plus Visual, selected popup, search and UI contexts. The selected popup's explicit foreground is respected rather than incorrectly inheriting syntax color. Scrollbar thumbs and whitespace markers are evaluated as painted indicators. Underlines and undercurls are checked as decorations against their relevant surfaces.

Surface entries have no text contrast requirement by themselves. The exported `gray5` is not part of the modeled ordinary syntax-background guarantee. Arbitrary integrations or custom terminal programs are not covered simply because they use a palette entry. The green popup fill against the menu and the gold selection tint against the page are below 3:1. The popup has an underline as its cue; the gold tint has no second cue. No additional color changes are recommended to resolve the current audited pairs.

## Fixed 256-color behavior

The fallback selects slots 16–255, avoiding user-configurable ANSI slots 0–15. Text approximations are selected from candidates that meet the contrast goal across modeled fallback backgrounds, then minimized by RGB distance. GUI and fallback measurements are separate because a visually similar terminal approximation can have materially different contrast.

The 256-color cube has much less hue resolution. It has no close light earth tones, so gray1–gray5 all use the neutral slot 253 and cannot be told apart. Bright blue falls back to teal and bright magenta to dark red. Several distinct GUI colors may map to the same slot. The wider truecolor spacing therefore does not imply equal fallback differentiation, and exact canonical Error/PmenuSel fills apply only to truecolor. Enable `termguicolors` for the reviewed RGB identity. Embedded terminal ANSI exports retain their existing ordering, including the black/bright-white role reversal; applications that assume black is always a dark foreground may need separate treatment.

## Iteration history and reproducibility

1. **01:** preserve highlight mappings first. The audit exposed shared-role errors and faint indicators, plus nearest-xterm failures. The failures and minimal recommendations remain recorded.
2. **02:** keep the RGB palette, correct seven foreground definitions, constrain xterm choices. The recorded default audit passes.
3. **03:** introduce exact canonical red/green surface roles. Text checks pass, but the expanded selection-state check identifies four editor/mode cue failures; the supplementary findings remain recorded.
4. **04:** add the dark popup underline. The expanded audit passes, but accent spacing remains compressed.
5. **05:** retain those UI fixes; widen accent spacing and lighten secondary backgrounds. Regenerate the palette, contrast matrices, Vim implementation, headless captures, reports and comparison assets. The expanded audit again passes.
6. **06:** warm the grays to the page's hue and space the surfaces evenly. Accents darken slightly.
7. **07:** soften Visual selection into a brown block, or a gold tint without inverse.
8. **08:** follow the current dark theme: add `dark_yellow` and `dim_red`, its new plugin, diff and strikethrough groups, and shared transparency. Existing light colors are unchanged.
9. **09:** add opt-in syntax backgrounds for strings, constants and comments. Existing light colors are unchanged.
10. **10:** follow the compacted dark theme: diagnostics color the underline instead of the code, and Vim's terminal status line uses the theme's colors. The palette is unchanged.

Canonical input hashes are recorded in every iteration. The light theme does not modify `palette.json` or `colors/srcery.vim`. Iteration 10 uses them as of `3784e21` and `c93448f`. The original input commits are `1176afc74f23dc4ff7c4f3bb116ea327b006f4bb` and `ae584b8320c6e74bd37ca908e45026163c086628`. The generator snapshots the theme and test palette; neither is a second canonical source.

For a subsequent iteration from adjacent checkouts:

```sh
python3 srcery-palette/tools/generate-light.py --iteration 11 --fix-ui --fix-cterm --canonical-ui --selection-underline --separated --warm-grays --soft-selection --syntax-backgrounds
python3 srcery-palette/tools/test-light.py
python3 srcery-vim/tests/run-light.py
python3 srcery-palette/tools/compare-light.py --iteration 11
python3 srcery-palette/tools/render-light-report.py srcery-palette/light/iterations/11
python3 srcery-palette/tools/render-light-comparison.py srcery-palette/light/comparison
python3 srcery-palette/tools/capture-native-ui.py
```

Generation and contrast checks use standard-library Python plus Vim and Neovim. PNG rendering additionally requires Playwright/Chromium; native-grid rendering requires msgpack/Pillow. On macOS, pass `--chromium` with a local Chrome path, and `--font` and `--header-font` for the native capture. The standalone colorscheme requires none of these at runtime. Existing iteration directories are not overwritten.

## Validation and visual review

Both headless editors load the theme, check GUI/cterm mappings, switch dark/light/dark, exercise options and color overrides, verify terminal exports and parse Python, Rust, TypeScript and Markdown fixtures. The ten Python tests pass for reference WCAG calculations, deterministic generation, gray warmth, complete color coverage, terminal color markings, package contents, selection contrast, syntax backgrounds, shared options and the recorded audit/hue constraints. Vint passes the generated theme and Vim test scripts. Browser rendering checks specimen counts and the interactive surface selector. Native popup capture asserts the actual RGB fills, text and underline.

The regenerated comparison images, iteration report and native popup/Error capture were visually inspected for iteration 08. This is an implementation visual review, not an assertion of final approval. The linked PRs remain drafts for appearance review.

No universal comfort, color-vision accessibility or whole-editor WCAG conformance claim is made. Contrast evidence applies to the recorded default pairs. Custom colors, backgrounds, actual Tree-sitter parsers and third-party integrations require separate verification. The remaining judgment is whether the deeper bright roles, ochre yellows and warm parchment meet the intended Srcery Light appearance.
