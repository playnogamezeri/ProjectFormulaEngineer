"""Run from the repo root with python3 -m unittest discover -s scripts."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import character_portraits as portraits


class PortraitsTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.assets = self.root / 'assets' / 'characters'
        self.manifest = self.assets / 'generated-portraits.json'
        self.styles = self.root / 'assets' / 'character-portrait.css'
        self.styles.parent.mkdir(parents=True)
        self.styles.touch()
        patcher = patch.multiple(portraits, ROOT=self.root, ASSETS=self.assets,
                                 MANIFEST=self.manifest, CSS=self.styles)
        patcher.start()
        self.addCleanup(patcher.stop)

    def page(self, relative, content=''):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('<html><head></head><body><h1>Alex</h1>'+content+'</body></html>',
                        encoding='utf-8')
        return path

    def asset(self, relative):
        path = self.assets / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch()
        return path

    def test_reviewed_roster_is_not_labeled_new_fan_art(self):
        target = self.page('universes/characters/example/alex.html')
        other = self.page('characters/example/alex.html')
        asset = 'reused-roster-portraits/example/alex.webp'
        source = 'example-roster.png'
        self.asset(asset)
        self.asset(source)
        (self.assets / 'reused-roster-portraits.json').write_text(json.dumps({
            'anime/example': {'alex': {'asset': asset, 'source': source, 'crop': [0, 0, 240, 320]}}
        }))
        self.assertIn('added', [row[4] for row in portraits.audit(True)])
        self.assertIn('MOTION4I roster artwork', target.read_text())
        self.assertNotIn('data-fan-illustration', target.read_text())
        self.assertNotIn('<img', other.read_text())

    def test_collection_and_title_isolation(self):
        pages = {scope: self.page(f'{root}/example/alex.html')
                 for scope, root in portraits.SCOPES.items()}
        different_film = self.page('characters/other/alex.html')
        film_path = 'fan-illustrations/film/alex.webp'
        tv_path = 'fan-illustrations/tv/alex.webp'
        self.asset(film_path)
        self.asset(tv_path)
        self.manifest.write_text(json.dumps({
            'film/example': {'alex': film_path},
            'television/example': {'alex': tv_path},
        }))
        rows = portraits.audit(True)
        self.assertEqual([row[4] for row in rows], ['missing', 'added', 'missing', 'added'])
        self.assertIn(film_path, pages['film'].read_text())
        self.assertIn(tv_path, pages['television'].read_text())
        self.assertIn('AI-generated fan illustration', pages['film'].read_text())
        self.assertNotIn('<img', different_film.read_text())
        self.assertNotIn('<img', pages['anime'].read_text())
        self.assertNotIn('added', [row[4] for row in portraits.audit(True)])

    def test_legacy_mapping_replaces_an_unnarrated_slot(self):
        path = self.page('universes/characters/bleach/alex.html',
                         '<section id="portrait"><div class="portrait">TITLE<br>'
                         'ARTWORK NOT YET ATTACHED</div></section>')
        asset = 'fan-illustrations/bleach/alex.webp'
        self.asset(asset)
        self.manifest.write_text(json.dumps({'bleach': {'alex': asset}}))
        portraits.audit(True)
        body = path.read_text()
        self.assertIn('<section id="portrait"><figure', body)
        self.assertNotIn('ARTWORK NOT YET ATTACHED', body)
        self.assertEqual(body.count('data-character-portrait'), 1)

    def test_television_visual_slot_and_wrapped_heading(self):
        path = self.page('television/characters/example/alex.html')
        body = path.read_text().replace('<h1>Alex</h1>', '<h1><em>Alex</em><br>Smith</h1>')
        path.write_text(body.replace('</body>',
            '<section id="poster"><h2>Character Visual Identity &amp; Archive Slot</h2>'
            '<div class="poster-placeholder"><b>CHARACTER PORTRAIT SLOT · PENDING VERIFIED ARTWORK</b>'
            '<span>Alex Smith</span><div class="caption">Example · Performer</div></div></section></body>'))
        asset = 'fan-illustrations/television/example/alex.webp'
        self.asset(asset)
        self.manifest.write_text(json.dumps({'television/example': {'alex': asset}}))
        portraits.audit(True)
        body = path.read_text()
        self.assertIn('alt="Alex Smith character portrait"', body)
        self.assertIn('id="poster"><h2>Character Visual Identity</h2><figure', body)
        self.assertNotIn('PENDING VERIFIED ARTWORK', body)

    def test_alternate_anime_dossiers_use_only_series_scoped_artwork(self):
        cases = {
            'attack-on-titan/hange-zo': 'hange-zoe.jpg',
            'beelzebub/baby-beel-beelzebub-iv': 'kaiser-iv.jpg',
            'beelzebub/hildegarde-hilda': 'hildegard.jpg',
            'beelzebub/zenj-r-saotome': 'zenjuro-saotome.jpg',
        }
        for profile, artwork in cases.items():
            with self.subTest(profile=profile):
                path = self.page(f'universes/characters/{profile}.html')
                other = self.page(f'characters/{profile}.html')
                self.asset(artwork)
                portraits.audit(True)
                self.assertIn(artwork, path.read_text())
                self.assertNotIn('<img', other.read_text())
        self.assertNotIn('added', [row[4] for row in portraits.audit(True)])

    def test_unknown_or_missing_files_are_rejected(self):
        self.asset('fan-illustrations/example/alex.webp')
        for manifest in (
            {'invalid/example': {'alex': 'fan-illustrations/example/alex.webp'}},
            {'film/example': {'alex': 'outside/alex.webp'}},
            {'example': {'alex': 'fan-illustrations/example/alex.webp'},
             'anime/example': {'alex': 'fan-illustrations/example/alex.webp'}},
        ):
            self.manifest.write_text(json.dumps(manifest))
            with self.assertRaises(ValueError):
                portraits.audit(False)
