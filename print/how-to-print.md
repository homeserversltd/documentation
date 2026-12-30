# How to Print the Sovereign Three Setup Booklets

This guide covers printing the folded setup booklets for **HomeServer**, **HomeSI**, and **HomeTV**, and rebuilding fresh PDFs from the `documentation` repository.

## 1. Pick the right file

Each appliance has two PDFs:

- **`*-Booklet.pdf`** — **Use this one for folded booklets.** Pages are already arranged 2-up in landscape saddle-stitch order (`[12|1]`, `[2|11]`, `[10|3]`, `[4|9]`, `[8|5]`, `[6|7]` for HomeServer; `[8|1]`, `[2|7]`, `[6|3]`, `[4|5]` for HomeSI and HomeTV) so you just print double-sided and fold in half:
  - `HomeServer-Booklet.pdf` (6 landscape sides = 3 sheets, folds to a 12-page booklet)
  - `HomeSI-Booklet.pdf` (4 landscape sides = 2 sheets, folds to an 8-page booklet)
  - `HomeTV-Booklet.pdf` (4 landscape sides = 2 sheets, folds to an 8-page booklet)
- **`*-Setup-Guide.pdf`** — Single-page A4 reading copy (for screen viewing, full-page printing, or manual imposition).

## 2. Printer settings

Open the `*-Booklet.pdf` file in Chromium (or your system PDF viewer) and print with these exact settings:

| Setting | Value |
|---|---|
| **Orientation** | **Landscape** |
| **Print on both sides (Duplex)** | **Yes** |
| **Binding / Flip edge** | **Flip on short edge** *(critical — long edge prints the backs upside down)* |
| **Paper size** | **A4** or **Letter** |
| **Scale** | **Fit to printable area** (or **100%** on A4) |
| **Quality** | **High / 600 dpi** |

> Always print **one test copy** first to verify alignment and flip-edge orientation before running a batch.

## 3. Fold and bind

1. Keep the printed sheets in the exact order they came out of the printer (3 sheets for HomeServer; 2 sheets for HomeSI and HomeTV).
2. Fold the stack in half once down the center crease so the black **HOMESERVER LLC** cover faces outward on the front.
3. Staple along the spine fold if desired. Pages now read sequentially from front to back.

## 4. Rebuilding the PDFs from `HOMESERVERSLTD/documentation`

From the root of the `documentation` repository:

```bash
# Build A4 reading copies AND 2-up folded booklets for all three appliances:
python3 print/build.py all --booklet

# Or build just one appliance:
python3 print/build.py homeserver --booklet
python3 print/build.py homesi --booklet
python3 print/build.py hometv --booklet
```

- Output is written to `print/dist/` (gitignored):
  - `print/dist/<appliance>-manual.pdf` (A4 reading copy)
  - `print/dist/<appliance>-booklet.pdf` (2-up landscape folded booklet)
- **Requirements:** Python 3 and Chromium (`chromium`, `chromium-browser`, or `google-chrome`). For `--booklet`, the script uses `pdfjam` if installed, and otherwise imposes automatically using `pdftoppm` (425 DPI) + headless Chromium.

### Manual `pdfjam` imposition (optional)

If you have `texlive-binextra` and `texlive-latexextra` installed and want to impose any A4 PDF by hand:

```bash
pdfjam --booklet true --landscape HomeServer-Setup-Guide.pdf --outfile HomeServer-Booklet.pdf
```

## 5. Quick troubleshooting

- **Back pages are upside down:** Change your printer's duplex setting from *Flip on long edge* to **Flip on short edge**.
- **Cover banner clipped at the edges:** Select **Fit to printable area** in the print dialog (most home printers have a 3–5 mm non-printable margin).
- **Page counts per booklet:** HomeServer is 12 pages (6 landscape sides, 3 sheets); HomeSI and HomeTV are each 8 pages (4 landscape sides, 2 sheets). All three fill their folded signatures with zero blank padding pages.
