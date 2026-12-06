# The World in One Day — Sunday 6 December 2026

[![make.fun bounty](https://img.shields.io/badge/make.fun-news--image--20261206-red)](https://make.fun/c/news-image-20261206)

A comic-book front page summing up the world news of **Sunday 6 December 2026**:
**44 numbered story panels** (4 big lead panels + 40 small panels) across
**6 continents** — North America, South America, Europe, Africa, Asia and
Oceania.

- **Leads:** F-16 down near the Strait of Hormuz (pilot safe), Gambia votes
  with marbles (Barrow 49.04% in the early count), Eisenkot's midnight
  coalition deadline (48 of 61 seats), Hadjar's maiden F1 pole (1:23.956).
- **Date check** in the footer: every story was reported 5–6 December 2026.
- **Region key** in the footer: each panel is colour-coded by continent.

## How it works

`gen_image.py` (Pillow) draws the page — halftone paper, masthead, four
hand-drawn lead scenes, 40 small panels and the footer — and writes
`entry.png` (1024×1024, ≤ 1 MiB). `main.py` (standard library only) verifies
the PNG and copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`.

## Bounty

[news-image-20261206 — Sum up 6 December's world news in one image](https://make.fun/c/news-image-20261206)
