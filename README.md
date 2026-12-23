# TX-R2 / SB2 Sticker Toolbox

Dreamcast VMU save editor for **Tokyo Xtreme Racer 2**, **Tokyo Highway Challenge 2** and **Shutokou Battle 2** — v1.1

[Polski](README.pl.md) · [Live (itch.io)](https://segasky.itch.io/tokyo-xtreme-racer-2-sticker-toolbox) · MIT License

## Overview

A browser-based tool for editing VMU save files from **Tokyo Xtreme Racer 2** (US/PAL), **Tokyo Highway Challenge 2** (PAL) and **Shutokou Battle 2** (JP) on the Sega Dreamcast.

No installation required — open the `.html` file in any modern browser.

---

## Supported Games

| Game | Region | Format |
|------|--------|--------|
| Tokyo Xtreme Racer 2 | US / PAL | `.VMS` `.DCI` |
| Tokyo Highway Challenge 2 | PAL | `.VMS` `.DCI` |
| Shutokou Battle 2 / 首都高バトル２ | JP | `.VMS` `.DCI` |

`.DCI` files (Nexus/emulator format) are auto-detected and converted to VMS internally.  
The VMU header CRC is recomputed automatically on every save — no external CRC fix needed.

---

## Tab: Extract 📤

Extract all 4 sticker images from a save file as PNG.

1. Drop a `.VMS` or `.DCI` file onto the drop zone (or click to browse).
2. Optionally enable **Upscale 8×** (default on) and **Clear colors under transparency**.
3. Click **Extract** — all 4 stickers appear as previews.
4. Download individually or use **Download all**.

**Technical format:**  
Stickers start at offset `0x259C`, stride `0x820` (32B ARGB1555 palette + 2048B 4bpp pixels).  
Image is stored upside-down, high nibble = left pixel. Palette is generated per-sticker via Median Cut.

---

## Tab: Import PNG → VMS 📥

Replace any sticker in the save with your own image.

1. Load the original `.VMS`/`.DCI` save.
2. Select the sticker slot (1–4).
3. Load a PNG image (64×64 recommended; any size is rescaled).
4. Preview updates live — click **Import into VMS**, then **Download modified VMS**.

**Color handling:**  
- PNG with ≤15 unique colors (logos, pixel art): exact palette is preserved, byte-identical to bswirl output.
- PNG with >15 colors (photos): Median Cut generates an optimal 16-color ARGB1555 palette.
- Floyd-Steinberg dithering is applied by default (toggle off for sharp edges).
- Alpha < 128 → transparent (index 0).

---

## Tab: Names & Plates ✏️

Edit car names and license plates stored in the save.

### Active car #1 name
The name of your currently active car (e.g. `93 Porsche Turbo`).  
Stored at offset `0xA49` as ASCII, max 13 visible characters.

### Cars in garage
All cars in your garage are listed with two editable fields each:

| Field | Max | Format | Notes |
|-------|-----|--------|-------|
| Car name | 16 chars | ASCII + special | Amber `♪●○◆` = special game symbols, preserved if not edited |
| License plate | 7 chars | A–Z, 0–9, space | Two rows: 3 chars top + 4 chars bottom |

**Special game-keyboard characters** (`♪` `●` `○` `◆` and others shown as `<hex>`) are preserved byte-exact unless you edit that specific field. If you do edit the field, only A–Z / 0–9 / space are encodable.

**Japanese plates (SB2 JP):** displayed as `JP plate` and locked read-only.  
The JP format stores prefecture/class/hiragana/number as ROM indices — not editable without the full ROM charmap.

### Defeated rivals
A read-only log of rivals you have beaten, with their license plates and CP earned.

---

## Save File Format Reference

```
0x0000  VMS header (128B)
0x0080  VMU icon data (n_icons × 512B)
0x0680  Game data start

0x0A49  Car #1 name (16B ASCII, stride 0x7C for all cars)
0x0A49 + 0x55  Car #1 license plate (8B)
                Format: [3 chars][0x00][4 chars], charmap A=0x00…Z=0x19, 0-9=0x1A…0x23, space=0x24
0x0BBD  Garage slot 0 name (first of 47 slots × 0x7C)
0x2281  Defeated rivals log (stride 0x14: [3B pad][4B CP u32LE][13B ASCII plate])
0x259C  Sticker 1 palette (32B ARGB1555 LE)
0x25BC  Sticker 1 pixels (2048B, 64×64 4bpp)
         … stride 0x820 for stickers 2–4
0x5000  End of file
```

**CRC:** CRC-CCITT (poly 0x1021, init 0x0000) over `[0 .. 0x80 + n_icons×0x200 + datasize)` with the CRC field zeroed. Recomputed automatically.

**DCI format:** 32B header `[1B type][3B 0x00][12B filename][8B timestamp][4B block count][8B pad]` followed by VMS data encoded as dword-reverse (each 4-byte group byte-swapped).

---

## Known Special Characters (TXR2 keyboard)

| Byte | Symbol | Unicode |
|------|--------|---------|
| `0x99` | ♪ | U+266A |
| `0x9B` | ● | U+25CF |
| `0x9C` | ○ | U+25CB |
| `0x9D` | ◆ | U+25C6 |
| `0x90` `0x91` `0x92` `0x94` `0x95` | `<hex>` | unknown — shown as hex code |

---

## Compatibility

Tested saves: US, PAL (THC), JP (SB2). Output verified byte-exact against [bswirl.kitsunet.org](https://bswirl.kitsunet.org/txr2stickers/).  
Works in Chrome, Firefox, Edge, Safari. No server required — fully offline.

---

*© 2005–2026 [Polski Portal SEGA-SKY](http://sega.c0.pl/) — Przemysław "Rolly" Robak*
