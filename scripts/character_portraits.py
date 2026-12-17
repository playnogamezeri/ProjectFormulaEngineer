"""Audit MOTION4I profiles and insert verified repository artwork. Python 3.10+."""
import argparse
from collections import Counter, defaultdict
import csv
from html import escape, unescape
import json
import os
from pathlib import Path
import re
import unicodedata
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets' / 'characters'
MANIFEST = ASSETS / 'generated-portraits.json'
CSS = ROOT / 'assets' / 'character-portrait.css'
SCOPES = {'anime': 'universes/characters', 'film': 'characters', 'television': 'television/characters'}
IMAGE = re.compile(r'<img\b[^>]*?\bsrc\s*=\s*["\']([^"\']+)["\'][^>]*>', re.I)
HEADING = re.compile(r'<h1\b[^>]*>(.*?)</h1\s*>', re.I | re.S)
BLEACH_SLOT = re.compile(r'<div class="portrait">[^<]*(?:<br\s*/?>[^<]*)*ARTWORK NOT YET ATTACHED</div>(?:\s*<p class="note">(?:The portrait slot is intentionally marked; no image is being represented as uploaded|Portrait slot retained until (?:an|a verified) image asset is attached to the repository)\.</p>)?', re.I)
TV_SLOT = re.compile(
    r'<div class="poster-placeholder">\s*<b>CHARACTER PORTRAIT SLOT · PENDING VERIFIED ARTWORK</b>'
    r'\s*<span>[^<]*</span>\s*<div class="caption">[^<]*</div>\s*</div>', re.I)


# No fuzzy matches: short names and reused names can point to different characters.
# Each exception is qualified by series, and has an explicitly selected asset.
ALIASES = {
    ('dragon-ball-z', 'son-goku-kakarot'): 'goku.svg',
    # Alternate dossiers for the same existing portrait subjects.
    ('attack-on-titan', 'hange-zo'): 'hange-zoe.jpg',
    ('beelzebub', 'baby-beel-beelzebub-iv'): 'kaiser-iv.jpg',
    ('beelzebub', 'hildegarde-hilda'): 'hildegard.jpg',
    ('beelzebub', 'zenj-r-saotome'): 'zenjuro-saotome.jpg',
    ('bleach', 'ichigo-kurosaki'): 'ichigo.svg',
    ('bleach', 'rukia-kuchiki'): 'rukia.svg',
    ('bleach', 'orihime-inoue'): 'orihime.svg',
    ('bleach', 'uryu-ishida'): 'uryu.svg',
    ('bleach', 'ury-ishida'): 'uryu.svg',
    ('naruto', 'naruto-uzumaki'): 'naruto.svg',
    ('naruto', 'sasuke-uchiha'): 'sasuke.svg',
    ('naruto', 'sakura-haruno'): 'sakura.svg',
    ('naruto', 'kakashi-hatake'): 'kakashi.svg',
    ('dragon-ball-z', 'son-goku'): 'goku.svg',
    ('dragon-ball-z', 'son-gohan'): 'gohan.svg',
}
AOT = {
    'annie-leonhart', 'armin-arlert', 'bertolt-hoover', 'connie-springer', 'eren-yeager',
    'erwin-smith', 'falco-grice', 'gabi-braun', 'grisha-yeager', 'hange-zoe',
    'historia-reiss', 'jean-kirstein', 'king-karl-fritz', 'levi-ackerman', 'mikasa-ackerman',
    'porco-galliard', 'reiner-braun', 'sasha-blouse', 'willy-tybur', 'ymir-fritz', 'ymir', 'zeke-yeager',
}
HEADERS = ('collection', 'series', 'character', 'page', 'status', 'artwork')

def slug(s):
    s = unicodedata.normalize('NFKD', unescape(s)).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', s.casefold()).strip('-')

def local_asset(page, value):
    u = urlsplit(unescape(value))
    if u.scheme or u.netloc or not u.path:
        return None
    asset = (page.parent / unquote(u.path)).resolve()
    return asset if asset.is_relative_to(ASSETS) and asset.is_file() else None

def names(page):
    base = ROOT / SCOPES['anime']
    if page.parent != base:
        return page.parent.name, slug(page.stem)
    s = slug(page.stem)
    for prefix in ('black-clover', 'beelzebub', 'berserk', 'akame-ga-kill'):
        if s.startswith(prefix + '-'):
            return prefix, s[len(prefix) + 1:]
    return ('attack-on-titan', s) if s in AOT else ('', s)

def relative(page, path):
    return Path(os.path.relpath(path, page.parent)).as_posix()

def render(page, body, heading, asset, name):
    src = escape(relative(page, asset), quote=True)
    generated = asset.is_relative_to(ASSETS / 'fan-illustrations')
    attrs = ' data-fan-illustration' if generated else ''
    dimensions = 'width="500" height="330"' if generated else 'width="240" height="320"'
    reused = asset.is_relative_to(ASSETS / 'reused-roster-portraits')
    caption = f'{escape(name)} · AI-generated fan illustration' if generated else f'{escape(name)} · MOTION4I roster artwork' if reused else escape(name)
    figure = (f'<figure class="archive-character-portrait" data-character-portrait{attrs}>'
              f'<img src="{src}" alt="{escape(name, quote=True)} character portrait" '
              f'{dimensions} decoding="async">'
              f'<figcaption>{caption}</figcaption></figure>')
    if BLEACH_SLOT.search(body):
        body = BLEACH_SLOT.sub(lambda _: figure, body, count=1)
    elif TV_SLOT.search(body):
        body = TV_SLOT.sub(lambda _: figure, body, count=1)
        body = body.replace('Character Visual Identity &amp; Archive Slot', 'Character Visual Identity', 1)
    else:
        body = body[:heading.end()] + '\n' + figure + '\n' + body[heading.end():]
    link = f'<link rel="stylesheet" href="{relative(page, CSS)}" data-portrait-styles>'
    return re.sub(r'</head\s*>', lambda m: link + m[0], body, count=1, flags=re.I)

def anime_asset(series, key):
    if (p := ALIASES.get((series, key))) and (ASSETS / p).is_file():
        return ASSETS / p
    if series == 'attack-on-titan' and key in AOT and (ASSETS / (key+'.jpg')).is_file():
        return ASSETS / (key+'.jpg')
    if series == 'beelzebub' and (ASSETS / (key+'.jpg')).is_file() and (ASSETS / ('beelzebub-'+key+'.svg')).is_file():
        return ASSETS / (key+'.jpg')
    if series == 'black-clover':
        matches = [p for ext in ('.png','.jpg','.webp') if (p := ASSETS/'Portraits'/(key+ext)).is_file()]
        if len(matches) == 1:
            return matches[0]
    if series == 'dragon-ball-z' and key in {'goku', 'gohan', 'vegeta', 'piccolo'} and (ASSETS/(key+'.svg')).is_file():
        return ASSETS/(key+'.svg')
    return None

def audit(apply):
    manifest = json.loads(MANIFEST.read_text(encoding='utf-8')) if MANIFEST.exists() else {}
    approved = {}
    for group, records in manifest.items():
        scope, sep, series = group.partition('/')
        if not sep:
            scope, series = 'anime', scope  # Legacy anime-only manifest keys.
        if scope not in SCOPES or not series or slug(series) != series:
            raise ValueError(f'Invalid portrait group: {group}')
        for key, path in records.items():
            if slug(key) != key:
                raise ValueError(f'Invalid profile slug: {key}')
            asset = (ASSETS / path).resolve()
            if not asset.is_relative_to(ASSETS / 'fan-illustrations') or not asset.is_file():
                raise ValueError(f'Missing or invalid fan illustration: {path}')
            qualified = scope, series, key
            if qualified in approved:
                raise ValueError(f'Duplicate portrait mapping: {group}/{key}')
            approved[qualified] = asset
    roster_path = ASSETS / 'reused-roster-portraits.json'
    roster = json.loads(roster_path.read_text(encoding='utf-8')) if roster_path.exists() else {}
    for group, records in roster.items():
        scope, sep, series = group.partition('/')
        if not sep or scope not in SCOPES or slug(series) != series:
            raise ValueError(f'Invalid roster group: {group}')
        for key, record in records.items():
            asset = (ASSETS / record['asset']).resolve()
            source = (ASSETS / record['source']).resolve()
            qualified = scope, series, key
            if slug(key) != key or qualified in approved:
                raise ValueError(f'Invalid or duplicate roster mapping: {group}/{key}')
            if not asset.is_relative_to(ASSETS / 'reused-roster-portraits') or not asset.is_file():
                raise ValueError(f'Missing roster portrait: {record["asset"]}')
            if not source.is_relative_to(ASSETS) or not source.is_file():
                raise ValueError(f'Missing roster source: {record["source"]}')
            approved[qualified] = asset
    pages = []
    used = defaultdict(set)
    for scope, directory in SCOPES.items():
        for page in sorted((ROOT / directory).rglob('*.html')):
            body = page.read_text(encoding='utf-8')
            title = HEADING.search(body)
            if not title:
                continue
            name_html = re.sub(r'<br\s*/?>', ' ', title[1], flags=re.I)
            name = ' '.join(unescape(re.sub(r'<[^>]+>', '', name_html)).split())
            series, key = names(page) if scope == 'anime' else (page.parent.name, slug(page.stem))
            tags = IMAGE.findall(body)
            found = next((a for v in tags if (a := local_asset(page, v))), None)
            if found:
                used[scope, series, key].add(found)
            pages.append((scope, series, key, page, body, title, name, tags, found))
    rows = []
    for scope, series, key, page, body, title, name, tags, found in pages:
        asset = found
        status = 'present' if found else 'needs-review' if tags else 'missing'
        if status == 'missing' and series:
            qualified = scope, series, key
            exact = used[qualified]
            if len(exact) == 1:
                asset = next(iter(exact))
            if not exact:
                if scope == 'anime':
                    asset = anime_asset(series, key)
                if not asset:
                    asset = approved.get(qualified)
            if asset and re.search(r'</head\s*>',body,re.I):
                status = 'added' if apply else 'available'
                if apply:
                    page.write_text(render(page, body, title, asset, name), encoding='utf-8')
        rows.append((scope, series, name, page.relative_to(ROOT).as_posix(), status,
                     asset.relative_to(ROOT).as_posix() if asset else ''))
    return rows

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true', help='Write only exact, series-specific matches.')
    parser.add_argument('--csv', type=Path, help='Optional output location for the coverage report.')
    args = parser.parse_args()
    rows = audit(args.apply)
    if args.csv:
        with args.csv.open('w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS)
            writer.writerows(rows)
    for scope in SCOPES:
        print(scope, dict(Counter(r[4] for r in rows if r[0] == scope)))
