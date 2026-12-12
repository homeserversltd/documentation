# Printed setup guides

The sources here are separate from the online manual. Install Python 3 and Chromium (or Chromium Browser or Google Chrome), then run from the repository root:

    python3 print/build.py hometv

The A4 reading copy is written to `print/dist/hometv-manual.pdf`. The builder accepts several appliance names, or `all` for every guide currently present. HomeSI and HomeServer sources can be added later; requesting an unavailable guide reports an error.

For a folded booklet, install `pdfjam` and run:

    python3 print/build.py hometv --booklet

This also creates `print/dist/hometv-booklet.pdf` using `pdfjam --booklet true --landscape`. Print that file in landscape on A4 or Letter paper, double-sided, flipping on the short edge. Fold the sheets in half. A4 or Letter sheets make a smaller-than-A4 folded page; use a larger sheet if a full A4 folded page is required. Print a sample before making a batch.

PDFs in `dist/` are generated locally and are not committed. `pdfinfo`, when installed, lets the builder report the page count.
