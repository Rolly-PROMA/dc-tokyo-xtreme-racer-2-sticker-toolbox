#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ekstraktor stickerow aut z sejwow Tokyo Xtreme Racer 2 (Dreamcast, plik VMS/VMU).

MODEL FORMATU (zweryfikowany 1:1 z narzedziem bswirl, 0/4096 roznicy):
  - Sekcja stickerow zaczyna sie na STALYM offsecie 0x259C.
  - 4 stickery, jednostka = 0x820 bajtow:
        [32 B palety][2048 B pikseli]
    Palety sticker i: 0x259C + i*0x820 ; piksele: +0x20 po palecie.
  - Paleta: 16 wpisow ARGB1555 (little-endian).
        bit15 = alpha (1=krycie, 0=przezroczysty)
        po 5 bitow R,G,B; rozszerzenie do 8 bitow przez << 3  (31 -> 248, 17 -> 136)
    Kazdy sticker ma WLASNA palete (stad zolte/pomaranczowe/zielone wzory).
  - Piksele: 64x64, 4 bpp LINIOWO, 32 bajty/wiersz, STARSZY nibbel = lewy piksel.
    Obraz jest zapisany DO GORY NOGAMI -> przy rysowaniu wiersz y trafia w (63-y).
    Bez twiddlingu, bez przesuniec.

bswirl na pikselu przezroczystym zachowuje RGB (alpha=0). Ten skrypt robi tak samo,
by dac wynik bajt-w-bajt; opcja --clean zeruje takie piksele do (0,0,0,0).
"""
import sys, struct, os
from PIL import Image

STICKER_BASE = 0x259C   # staly offset palety pierwszego stickera w sejwie TXR2
STICKER_STRIDE = 0x820  # 32 B palety + 2048 B pikseli
PAL_BYTES = 0x20
PIX_BYTES = 0x800
NUM_STICKERS = 4
W = H = 64


def read_palette(data, off):
    pal = []
    for k in range(16):
        v = struct.unpack('<H', data[off + k*2: off + k*2 + 2])[0]
        a = (v >> 15) & 1
        r = (v >> 10) & 31
        g = (v >> 5) & 31
        b = v & 31
        pal.append((r << 3, g << 3, b << 3, 255 if a else 0))
    return pal


def decode_sticker(data, pal_off, pix_off, clean=False):
    pal = read_palette(data, pal_off)
    img = Image.new('RGBA', (W, H))
    px = img.load()
    for y in range(H):
        for x in range(W):
            b = data[pix_off + y*32 + (x // 2)]
            idx = (b >> 4) & 0x0F if x % 2 == 0 else b & 0x0F   # hi = lewy piksel
            col = pal[idx]
            if clean and col[3] == 0:
                col = (0, 0, 0, 0)
            px[x, H - 1 - y] = col                              # zapis do gory nogami
    return img


def extract(vms_path, out_dir='.', upscale=8, clean=False):
    data = open(vms_path, 'rb').read()
    if len(data) != 20480:
        print(f'! Uwaga: rozmiar {len(data)} B, typowy sejw TXR2 ma 20480.')
    desc = data[0x10:0x30].decode('ascii', 'replace').rstrip()
    print(f'Gra: {desc}')
    base = os.path.splitext(os.path.basename(vms_path))[0]
    os.makedirs(out_dir, exist_ok=True)
    out = []
    for i in range(NUM_STICKERS):
        pal_off = STICKER_BASE + i * STICKER_STRIDE
        pix_off = pal_off + PAL_BYTES
        img = decode_sticker(data, pal_off, pix_off, clean)
        p = os.path.join(out_dir, f'{base}_sticker_{i+1}.png')
        img.save(p); out.append(p)
        if upscale > 1:
            img.resize((W*upscale, H*upscale), Image.NEAREST).save(
                os.path.join(out_dir, f'{base}_sticker_{i+1}_{upscale}x.png'))
        print(f'  sticker {i+1}: paleta@0x{pal_off:x} piksele@0x{pix_off:x} -> {p}')
    return out


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('-')]
    clean = '--clean' in sys.argv
    if not args:
        print('Uzycie: python3 txr2_sticker_extract.py plik.VMS [katalog] [--clean]')
        sys.exit(1)
    extract(args[0], args[1] if len(args) > 1 else '.', clean=clean)
