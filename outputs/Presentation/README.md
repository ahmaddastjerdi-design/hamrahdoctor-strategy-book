# Partnership Prospectus

A persuasive, board-grade pitch inviting CinnaGen (and other biopharma) to join Hamrah Doctor as a
flagship strategic partner in a physician-centered clinical intelligence ecosystem.

## Files
- `HamrahDoctor-Partnership-Prospectus.html` — self-contained (fonts + visuals embedded; opens anywhere)
- `HamrahDoctor-Partnership-Prospectus.pdf` — print-rendered (A4), for sharing / board packs

## Design
Print-first editorial system ("Clinical Signal"): deep teal-black feature bands + clinical-paper
reading sections; jade vital-sign accent; DejaVu Serif display / Sans body / Mono data. Signature
hand-built SVGs: ECG hero, the care→monitoring→evidence→learning loop, the ecosystem map, the
strategic-fit heatmap, and the expansion-readiness panel.

## Evidence discipline (per constitution)
- Platform capabilities are **company-stated** (marked †); AI clinical features framed **advisory**,
  validation status not claimed.
- Epidemiology/connectivity figures carry **public sources** (WHO, IHME/GBD, Iran STEPS 2021,
  DataReportal, ITU, World Bank), research-grade pending full-text verification.
- CinnaGen fit uses **verified public products**; **no market sizes are invented**; unverifiable
  figures were omitted, not estimated. Sources/method stated in the document footer.

## Rebuild
`python3 ../../build/inline_fonts.py <src.html> <out.html>` embeds fonts; render PDF with
`chromium --headless --print-to-pdf`.
