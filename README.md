![competition](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)
![rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/dewikagura/cutest-puppy-draw/rank.svg)
![reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/dewikagura/cutest-puppy-draw/reward.svg)

# The Little Dachshund — Draw the Cutest Puppy

Entry for the [make.fun bounty "Draw the Cutest Puppy"](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8).

One original flat-vector illustration of a caramel dachshund puppy sitting
front-facing: extra-long floppy ears framing a big round head, oversized
glossy dark eyes, pink blush cheeks, a cream muzzle with a little tongue
peeking out, a red collar with a gold tag, and tiny cream paws. Warm
peach-and-cream palette on a clean background with a soft apricot disc —
cute at a glance, even at 300 px. Drawn entirely by code — no photo, no
copied image, no AI-generated image, no text, no watermark.

## The picture

- **The puppy** — one hero, face forward, filling the frame: big round head,
  long floppy ears, oversized eyes with highlights, pink nose, blush cheeks,
  and a small pink tongue for the charm of the moment.
- **The details** — cream chest patch and muzzle, red collar with a gold tag,
  tiny front paws with toe lines, and a small curled tail peeking out.
- **The setting** — a soft apricot disc, a blurred ground shadow, and a few
  tiny sparkles; nothing else competes with the puppy.

## How it is built

`draw.py` draws the picture with Pillow at 2048×2048 and downscales it to
`entry.png` at exactly 1024×1024 (fixed coordinates, no randomness, no
network, no clock — two runs produce byte-identical output). `main.py`
(Python 3, standard library only) copies that held image to
`/output/entry.png`, so both grading runs write byte-identical output with
no network at runtime.

## Run it

```sh
python3 draw.py          # rebuild entry.png (deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`out/entry.png` is a PNG, 1024×1024, under 1 MiB.
