# Printed setup guides

The sources here are separate from the online manual. Install Python 3 and Chromium (or Chromium Browser or Google Chrome), then run from the repository root:

    python3 print/build.py hometv

The A4 reading copy is written to `print/dist/hometv-manual.pdf`. Choose `homeserver`, `homesi`, or `hometv`, list several names, or use `all` to build all three guides.

For a folded booklet, run:

    python3 print/build.py hometv --booklet

This also creates `print/dist/hometv-booklet.pdf`. The builder uses `pdfjam` if installed; otherwise it automatically uses `pdftoppm` and headless Chromium. Print that file in landscape on A4 or Letter paper, double-sided, flipping on the short edge. Fold the sheets in half. A4 or Letter sheets make a smaller-than-A4 folded page; use a larger sheet if a full A4 folded page is required. Print a sample before making a batch.

PDFs in `dist/` are generated locally and are not committed. `pdfinfo`, when installed, lets the builder report the page count.
