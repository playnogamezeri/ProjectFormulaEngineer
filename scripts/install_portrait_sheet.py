"""Split a reviewed, equal-grid contact sheet and register exact profile matches."""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageOps

from character_portraits import ASSETS, MANIFEST, audit, names, ROOT, slug


def install(sheet, group, rows, columns, roster, gutter=0.012):
    scope, sep, title = group.partition('/')
    if not sep or scope not in {'anime', 'film', 'television'} or not title or slug(title) != title:
        raise ValueError('Use a collection/title group, for example anime/bleach.')
    if len(roster) != rows * columns:
        raise ValueError('Provide one entry per cell, using "-" for a skipped cell.')
    keys = [key for key in roster if key != '-']
    if not keys or len(set(keys)) != len(keys):
        raise ValueError('Provide distinct profile slugs.')
    available = {names(ROOT / page)[1] if scope == 'anime' else slug(Path(page).stem)
                 for collection, series, _, page, status, _ in audit(False)
                 if collection == scope and series == title and status == 'missing'}
    if not set(keys) <= available:
        raise ValueError(f'Not currently missing in {group}: {", ".join(sorted(set(keys)-available))}')
    manifest = json.loads(MANIFEST.read_text(encoding='utf-8')) if MANIFEST.exists() else {}
    if scope == 'anime' and title in manifest:
        if group in manifest:
            raise ValueError(f'Duplicate manifest groups for {title}')
        manifest[group] = manifest.pop(title)
    record = manifest.setdefault(group, {})
    folder = ASSETS / 'fan-illustrations' / scope / title
    candidates = {key: folder / (key + '.webp') for key in keys}
    if set(keys) & record.keys() or any(target.exists() for target in candidates.values()):
        raise ValueError('A target image or mapping already exists; no files overwritten.')
    with Image.open(sheet) as source:
        image = ImageOps.exif_transpose(source).convert('RGB')
    w, h = image.size
    dx, dy = w / columns, h / rows
    if min(dx, dy) < 140:
        raise ValueError('The sheet is too small for legible crops.')
    folder.mkdir(parents=True, exist_ok=True)
    for i, key in enumerate(roster):
        if key == '-':
            continue
        row, column = divmod(i, columns)
        x0, y0 = round((column+gutter)*dx), round((row+gutter)*dy)
        x1, y1 = round((column+1-gutter)*dx), round((row+1-gutter)*dy)
        tile = image.crop((x0, y0, x1, y1))
        backing = tile.getpixel((1, 1))
        result = ImageOps.pad(tile, (500, 330), method=Image.Resampling.LANCZOS, color=backing)
        target = candidates[key]
        result.save(target, format='WEBP', quality=82, method=6)
        record[key] = target.relative_to(ASSETS).as_posix()
    MANIFEST.write_text(json.dumps(manifest, indent=2, sort_keys=True)+'\n', encoding='utf-8')
    return len(keys)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('sheet', type=Path)
    p.add_argument('group', help='Collection and title, such as anime/bleach.')
    p.add_argument('dimensions', help='ROWSxCOLS, e.g. 3x3.')
    p.add_argument('roster', nargs='+', help='Slugs in row-major order, "-" for skipped tiles.')
    args = p.parse_args()
    try:
        rows, columns = map(int, args.dimensions.lower().split('x'))
        if rows < 1 or columns < 1:
            raise ValueError('Rows and columns must be positive.')
        count = install(args.sheet, args.group, rows, columns, args.roster)
    except (ValueError, OSError) as error:
        p.error(str(error))
    print(f'Registered {count} portraits; use character_portraits.py --apply to attach them.')
