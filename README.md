# sweep-softbox-formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/tukangfitnah/sweep-softbox-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/tukangfitnah/sweep-softbox-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for the make.fun bounty "The Product Photo Prompt Formula": one
reusable fill-in AI image prompt that turns any small product into a
studio-quality e-commerce photo, plus one filled example (a 30ml amber
glass serum bottle).

Every photography decision is locked as a slot with concrete options a
lay seller can pick without guessing — product, surface, background,
lighting (softbox 45° left + bounce right), angle, lens (85mm f/8 or
100mm macro f/5.6), and style — while the tail fixes the parts sellers
usually forget: square 1:1, product filling 70% of frame, blank label
to camera (so the model invents no gibberish text), true color, and no
hands, props, glare, or extras. The example mirrors the formula slot by
slot, so swapping in another product is mechanical.

## How it works

`main.py` is standard-library-only Python. It writes the entry text
(753 characters, 100 words, UTF-8) to `/output/entry.txt` when
`/output` exists, otherwise to `./entry.txt` in the working directory.

Run it with:

```sh
python3 main.py
```
