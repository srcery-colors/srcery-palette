#!/usr/bin/env python3
"""Check WCAG references, canonical provenance, and candidate reproducibility."""
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('light', ROOT / 'tools/generate-light.py')
light = importlib.util.module_from_spec(spec)
spec.loader.exec_module(light)


class LightPaletteTests(unittest.TestCase):
    def test_wcag_reference_values_and_threshold(self):
        self.assertEqual(light.contrast('#000000', '#FFFFFF'), 21)
        self.assertEqual(light.contrast('#FFFFFF', '#FFFFFF'), 1)
        self.assertAlmostEqual(light.contrast('#00FF00', '#000000'), 15.304, places=3)
        self.assertLess(light.contrast('#777777', '#FFFFFF'), 4.5)
        self.assertGreater(light.contrast('#767676', '#FFFFFF'), 4.5)

    def test_candidate_is_reproducible_from_canonical(self):
        canonical = json.loads((ROOT / 'palette.json').read_text())
        expected = json.loads((ROOT / 'palette-light.json').read_text())
        metadata = json.loads((ROOT / 'light/latest.json').read_text())
        self.assertEqual(light.generate_palette(canonical, 4.5, fix_cterm=True,
                                               canonical_ui=metadata.get('canonical_ui', False),
                                               separated=metadata.get('separated', False),
                                               warm_grays=metadata.get('warm_grays', False),
                                               soft_selection=metadata.get('soft_selection', False),
                                               syntax_backgrounds=metadata.get('syntax_backgrounds', False)), expected)
        vim = ROOT.parent / 'srcery-vim'
        if vim.exists():
            self.assertEqual(light.generate_vim((vim / 'colors/srcery.vim').read_text(), expected, True,
                                               metadata.get('canonical_ui', False),
                                               metadata.get('selection_underline', False)),
                             (vim / 'colors/srcery-light.vim').read_text())
            self.assertEqual(expected, json.loads((vim / 'tests/light-palette.json').read_text()))

    def test_gray_surfaces_are_as_warm_as_the_page(self):
        palette = json.loads((ROOT / 'palette-light.json').read_text())
        page = palette['black']
        previous = 1
        for name, ratio in light.WARM_GRAYS.items():
            value = palette[name]['hex']
            self.assertLess(abs(light.hls(value)[0] - light.hls(page['hex'])[0]) * 360, 3, name)
            self.assertGreaterEqual(light.hls(value)[2], .55, name)
            self.assertGreater(light.contrast(value, page['hex']), previous, name)
            self.assertNotEqual(palette[name]['index'], page['index'], name)
            previous = light.contrast(value, page['hex'])

    def test_every_canonical_color_has_a_light_version(self):
        canonical = json.loads((ROOT / 'palette.json').read_text())
        palette = json.loads((ROOT / 'palette-light.json').read_text())
        self.assertEqual(set(canonical) - set(palette), set())
        for name in ('dark_yellow', 'dim_red'):
            self.assertGreater(light.contrast(palette['bright_white']['hex'], palette[name]['hex']), 10, name)

    def test_only_the_base_colors_are_terminal_colors(self):
        names = [{name for name, entry in json.loads((ROOT / file).read_text()).items() if entry['termcol']}
                 for file in ('palette.json', 'palette-light.json')]
        self.assertEqual(names[0], names[1])
        self.assertEqual(len(names[1]), 16)

    def test_package_includes_the_light_files(self):
        files = json.loads((ROOT / 'package.json').read_text())['files']
        self.assertLessEqual({'palette-light.json', 'srcery-light.css'}, set(files))

    def test_selection_is_visible_and_readable(self):
        palette = json.loads((ROOT / 'palette-light.json').read_text())
        for color in (lambda e: e['hex'], lambda e: light.XTERM[e['index']]):
            page, tint, block = (color(palette[n]) for n in ('black', 'selection_tint', 'selection_block'))
            self.assertNotEqual(tint, page)
            self.assertGreaterEqual(light.contrast(page, block), 4.5)
            for name, entry in palette.items():
                if name not in light.SURFACES and name != 'gray6':
                    self.assertGreaterEqual(light.contrast(color(entry), tint), 4.5, name)

    def test_syntax_backgrounds_are_distinct_and_readable(self):
        palette = json.loads((ROOT / 'palette-light.json').read_text())
        for color in (lambda e: e['hex'], lambda e: light.XTERM[e['index']]):
            surfaces = [color(palette[n]) for n in ('black', 'selection_tint', *light.SYNTAX_TINTS)]
            self.assertEqual(len(set(surfaces)), len(surfaces))
            for group, (text, tint, _) in light.TINTED_SYNTAX.items():
                self.assertGreaterEqual(light.contrast(color(palette[text]), color(palette[tint])), 4.5, group)

    def test_options_fall_back_to_shared_names(self):
        palette = json.loads((ROOT / 'palette-light.json').read_text())
        options = {name: default for name, default in light.OPTIONS.items() if name != 'guisp_fallback'}
        block = ''.join(f"      \\ 'srcery_{name}': {default},\n" for name, default in options.items())
        source = ("let g:srcery_background = get(g:, 'srcery_background', g:srcery_black)\n"
                  "let g:srcery_background_cterm = get(g:, 'srcery_background_cterm', "
                  "g:srcery_background ==? 'NONE' ? 'NONE' : 0)\n"
                  f"call extend(g:, {{\n{block}      \\ }}, 'keep')\n"
                  "if !exists('g:srcery_guisp_fallback')\n"
                  "      \\ || index(['fg', 'bg'], g:srcery_guisp_fallback) == -1\n"
                  "  let g:srcery_guisp_fallback='NONE'\nendif\n")
        source += ''.join(f"let s:{name} = g:srcery_{name} ? '{name},' : ''\n" for name in light.OPTIONS)
        source += "call s:HL('Visual', s:none, s:gray3, s:inverse)\n"
        source += ("let s:background = [g:srcery_background, g:srcery_background_cterm]\n"
                   '\n" vim: set sw=2 :\n')
        result = light.generate_vim(source, palette)
        for name, default in light.OPTIONS.items():
            self.assertIn(f"let s:opt_{name} = get(g:, 'srcery_light_{name}', "
                          f"get(g:, 'srcery_{name}', {default}))", result)
            self.assertIn(f'let s:{name} = s:opt_{name} ?', result)
        # Saving a resolved option would hide later changes to the shared one.
        self.assertNotIn('let g:srcery_light_', result)
        self.assertIn('let s:background = [s:opt_background, s:opt_background_cterm]', result)
        # A terminal slot of 0 would give the light theme a black page.
        self.assertIn(f"? 'NONE' : {palette['black']['index']})\n", result)
        with self.assertRaisesRegex(ValueError, 'new_color'):
            light.generate_vim(source + "call extend(g:, {'srcery_new_color': '#123456'}, 'keep')\n", palette)
        # A changed default would otherwise differ silently between the themes.
        with self.assertRaisesRegex(ValueError, 'block of options'):
            light.generate_vim(source.replace("'srcery_bold': 1", "'srcery_bold': 0"), palette)
        with self.assertRaises(ValueError):
            light.generate_vim('', palette)

    def test_audit_and_accent_hue_constraints(self):
        metadata = json.loads((ROOT / 'light/latest.json').read_text())
        result = json.loads((ROOT / 'light/iterations' / metadata['iteration'] / 'contrast.json').read_text())
        self.assertEqual({p['editor'] for p in result['pairs']}, {'vim', 'nvim'})
        self.assertEqual({p['mode'] for p in result['pairs']}, {'gui', 'cterm'})
        self.assertEqual(result['failures'], [])
        for pair in result['pairs']:
            self.assertGreaterEqual(pair['ratio'], pair['target'], str(pair))
        canonical = json.loads((ROOT / 'palette.json').read_text())
        palette = json.loads((ROOT / 'palette-light.json').read_text())
        self.assertEqual(palette['error_red']['hex'], canonical['red']['hex'])
        self.assertEqual(palette['selection_green']['hex'], canonical['bright_green']['hex'])
        for name in ('red', 'green', 'yellow', 'blue', 'magenta', 'cyan', 'orange',
                     'bright_orange', 'bright_red', 'bright_green', 'bright_yellow',
                     'bright_blue', 'bright_magenta', 'bright_cyan', 'teal'):
            h0 = light.hls(canonical[name]['hex'])[0]
            h1 = light.hls(palette[name]['hex'])[0]
            self.assertLess(abs(((h1 - h0) * 360 + 180) % 360 - 180), 1, name)


if __name__ == '__main__':
    unittest.main()
