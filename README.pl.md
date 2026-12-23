# TX-R2 / SB2 Sticker Toolbox

Edytor sejwów VMU Dreamcast do gier **Tokyo Xtreme Racer 2**, **Tokyo Highway Challenge 2** and **Shutokou Battle 2** — v1.1

[English](README.md) · [Online (itch.io)](https://segasky.itch.io/tokyo-xtreme-racer-2-sticker-toolbox) · MIT License

## Opis

Narzędzie przeglądarkowe do edycji sejwów VMU z gier **Tokyo Xtreme Racer 2** (US/PAL), **Tokyo Highway Challenge 2** (PAL) i **Shutokou Battle 2** (JP) na Sega Dreamcast.

Nie wymaga instalacji — otwórz plik `.html` w dowolnej nowoczesnej przeglądarce.

---

## Obsługiwane gry

| Gra | Region | Format |
|-----|--------|--------|
| Tokyo Xtreme Racer 2 | US / PAL | `.VMS` `.DCI` |
| Tokyo Highway Challenge 2 | PAL | `.VMS` `.DCI` |
| Shutokou Battle 2 / 首都高バトル２ | JP | `.VMS` `.DCI` |

Pliki `.DCI` (format Nexus/emulatory) są automatycznie wykrywane i konwertowane.  
Suma kontrolna CRC nagłówka VMU jest przeliczana automatycznie po każdym zapisie.

---

## Zakładka: Extract 📤 — Ekstrakcja stickerów

Wyciąga wszystkie 4 naklejki z sejwa jako PNG.

1. Upuść plik `.VMS` lub `.DCI` na strefę upuszczania (lub kliknij aby wybrać).
2. Opcjonalnie włącz **Upscale 8×** (domyślnie) lub **Clear colors under transparency**.
3. Kliknij **Extract** — pojawią się podglądy 4 stickerów.
4. Pobierz pojedynczo lub użyj **Download all**.

---

## Zakładka: Import PNG → VMS 📥 — Import grafiki

Zastępuje wybrany sticker własną grafiką.

1. Wczytaj oryginalny sejw `.VMS`/`.DCI`.
2. Wybierz slot (1–4).
3. Wczytaj obraz PNG (zalecane 64×64; inne rozmiary są przeskalowane).
4. Podgląd aktualizuje się na żywo — kliknij **Import into VMS**, następnie **Download modified VMS**.

**Obsługa kolorów:**  
- PNG z ≤15 unikalnymi kolorami: paleta zachowana identycznie jak w bswirl.
- PNG z >15 kolorami (zdjęcia): automatyczny Median Cut do 16 kolorów ARGB1555.
- Floyd-Steinberg dithering domyślnie włączony.

---

## Zakładka: Names & Plates ✏️ — Nazwy i tablice

Edycja nazw aut i tablic rejestracyjnych przechowywanych w sejwie.

### Nazwa aktywnego auta #1
Nazwa aktualnie prowadzonego auta (np. `93 Porsche Turbo`).

### Cars in garage — Garaż
Lista wszystkich aut z dwoma polami edycji:

| Pole | Max | Format | Uwagi |
|------|-----|--------|-------|
| Nazwa auta | 16 znaków | ASCII + specjalne | Bursztynowe `♪●○◆` = symbole klawiatury gry, zachowane jeśli nie edytujesz |
| Tablica | 7 znaków | A–Z, 0–9, spacja | Dwurzędowa: 3 znaki górny + 4 znaki dolny |

**Znaki specjalne klawiatury TXR2** (`♪` `●` `○` `◆` i inne jako `<hex>`) są zachowywane bajt w bajt o ile nie edytujesz danego pola.

**Tablice japońskie (SB2 JP):** wyświetlane jako `JP plate`, zablokowane.  
Format JP przechowuje prefekturę/klasę/hiraganę/numer jako indeksy ROM — bez pełnego charmap ROM nie jest edytowalny.

### Defeated rivals — Pokonani rywale
Tylko do odczytu. Lista pokonanych rywali z tablicami i zdobytymi CP.

---

## Format pliku sejwa — skrót techniczny

Szczegóły dla programistów i zaawansowanych użytkowników — patrz sekcja angielska.

---

## Zgodność i weryfikacja

Testowane sejwy: US, PAL (THC), JP (SB2).  
Wynik zweryfikowany bajt po bajcie względem [bswirl.kitsunet.org](https://bswirl.kitsunet.org/txr2stickers/).  
Działa w Chrome, Firefox, Edge, Safari. W pełni offline.

---

*© 2005–2026 [Polski Portal SEGA-SKY](http://sega.c0.pl/) — Przemysław "Rolly" Robak*
