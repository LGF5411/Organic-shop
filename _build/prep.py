#!/usr/bin/env python3
# Подготовка картинок Organic Shop: композиции баннера -> слои (банка + отдельные ингредиенты),
# миниатюры товаров и фото категорий. Запуск: python3 -I _build/prep.py  (исходники в /home/claude/os_src/all)
import os, sys, json, glob
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.environ.get('OS_SRC', '/home/claude/os_src/all')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import SLIDES, CATS, IMG_PICK, image_handles

def src(handle):
    pick = IMG_PICK.get(handle)
    if pick: return os.path.join(SRC, f'{handle}__{pick}.png')
    fs = sorted(glob.glob(os.path.join(SRC, handle + '__*.png')))
    return fs[0] if fs else None

def save(im, path, q=88):
    im.save(path, 'WEBP', quality=q, method=6, alpha_quality=100)

def layers(handle, key):
    im = Image.open(src(handle)).convert('RGBA'); W, H = im.size
    a = np.array(im); A = a[..., 3]
    core = A > 40
    lab, k = ndimage.label(core)
    areas = ndimage.sum(core, lab, range(1, k + 1)); tot = core.sum()
    order = sorted([(ar, i + 1) for i, ar in enumerate(areas) if ar > tot * 0.006], reverse=True)[:8]
    L = np.zeros(lab.shape, np.int32)
    for n, (_, i) in enumerate(order): L[lab == i] = n + 1
    _, (iy, ix) = ndimage.distance_transform_edt(L == 0, return_indices=True)
    assign = L[iy, ix]
    out = []; cx0, cy0 = W / 2, H / 2
    for n in range(1, len(order) + 1):
        m = (assign == n) & (A > 0)
        ys, xs = np.nonzero(m); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        lay = a.copy(); lay[..., 3] = np.where(m, A, 0)
        crop = Image.fromarray(lay[y0:y1, x0:x1], 'RGBA')
        name = f'{key}-{n - 1}.webp'; save(crop, os.path.join(ROOT, 'img', 'h', name), 90)
        cy, cx = ys.mean(), xs.mean()
        out.append(dict(f=f'img/h/{name}', x=round(x0 / W * 100, 3), y=round(y0 / H * 100, 3), w=round((x1 - x0) / W * 100, 3), h=round((y1 - y0) / H * 100, 3),
                        cx=round((cx - cx0) / W, 3), cy=round((cy - cy0) / H, 3), share=round(float(m.sum()) / float((A > 0).sum()), 3), main=n == 1))
    return dict(ar=round(W / H, 4), layers=out, src=(W, H))

def thumb(handle, size, kind):
    p = src(handle)
    if not p: return None
    im = Image.open(p).convert('RGBA'); A = np.array(im)[..., 3]
    if kind == 'jar':  # только самая большая часть (банка), без отдельных ингредиентов
        lab, k = ndimage.label(A > 40)
        if k:
            big = 1 + int(np.argmax(ndimage.sum(A > 40, lab, range(1, k + 1))))
            m = ndimage.binary_dilation(lab == big, iterations=3); arr = np.array(im); arr[..., 3] = np.where(m, arr[..., 3], 0); im = Image.fromarray(arr, 'RGBA')
    im = im.crop(im.getbbox())
    im.thumbnail((size, size), Image.LANCZOS)
    name = f'{handle}-{kind}.webp'; save(im, os.path.join(ROOT, 'img', 'p', name), 80 if kind == 'big' else 84)
    return (f'img/p/{name}', im.width, im.height)

if __name__ == '__main__':
    os.makedirs(os.path.join(ROOT, 'img', 'h'), exist_ok=True); os.makedirs(os.path.join(ROOT, 'img', 'p'), exist_ok=True)
    meta = {'hero': {}, 'img': {}}
    old = {}
    if os.path.exists(os.path.join(ROOT, '_build', 'images.json')) and '--layers' not in sys.argv:
        old = json.load(open(os.path.join(ROOT, '_build', 'images.json'))).get('hero', {})
    for s in SLIDES + CATS:
        meta['hero'][s['key']] = old.get(s['key']) or layers(s['hero'], s['key'])
    for h, kinds in image_handles().items():
        for kind, size in kinds:
            f0 = os.path.join(ROOT, 'img', 'p', f'{h}-{kind}.webp')
            if os.path.exists(f0) and '--all' not in sys.argv:
                w0, h0 = Image.open(f0).size; meta['img'][f'{h}|{kind}'] = (f'img/p/{h}-{kind}.webp', w0, h0); continue
            r = thumb(h, size, kind)
            if r: meta['img'][f'{h}|{kind}'] = r
            else: print('no image', h)
    json.dump(meta, open(os.path.join(ROOT, '_build', 'images.json'), 'w'), indent=0)
    # контрольный лист: слои обведены рамками
    if '--sheet' in sys.argv:
        S = 520; sheet = Image.new('RGB', (S * 3, S * 2), (240, 236, 230)); d = ImageDraw.Draw(sheet)
        for n, s in enumerate(SLIDES):
            hm = meta['hero'][s['key']]; ox, oy = (n % 3) * S, (n // 3) * S
            for L in hm['layers']:
                im = Image.open(os.path.join(ROOT, L['f'])); w = round(L['w'] / 100 * S); h = round(L['h'] / 100 * S)
                im = im.resize((max(1, w), max(1, h))); x = ox + round(L['x'] / 100 * S); y = oy + round(L['y'] / 100 * S)
                sheet.paste(im, (x, y), im); d.rectangle((x, y, x + w, y + h), outline=(255, 0, 90) if not L['main'] else (0, 120, 255), width=2)
            d.text((ox + 6, oy + 4), f"{s['key']} layers={len(hm['layers'])}", fill=(0, 0, 0))
        sheet.save(os.path.join(ROOT, '_build', 'layers-sheet.jpg'), quality=82)
    print('ok', len(meta['img']), 'images')
