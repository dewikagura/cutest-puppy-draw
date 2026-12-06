# Strategy — Draw the Cutest Puppy

## Reference observations (studied before coding)
- Flat-vector puppy illustrations (TinyVectors dog set, Etsy puppy-face
  bundles, TemplateMonster cartoon dogs): the ones that read cute at a
  glance share one hero subject, face forward, oversized round eyes with
  highlights, floppy ears, a warm palette, and a clean background. Side
  views and busy scenes dilute the face; the face does the work.
- Dachshund cliparts (Clipart Library, freedesignfile): most are side-view,
  standing, black-and-tan, or full-body long shots — the breed's long ears
  and short legs are the joke, but the front-facing sitting pose is rare.
- Pattern from our own image-contest entries: one lead subject, flat vector
  drawn by code, readable at ~300px, warm palette, no text, no watermark.

## Concept
A caramel dachshund puppy sitting front-facing, an uncommon pose for the
breed. Extra-long floppy ears frame a big round head; oversized glossy dark
eyes with highlights, pink blush cheeks, a cream muzzle with a little pink
tongue peeking out, a red collar with a gold tag, cream chest patch and tiny
front paws, a small curled tail. Warm peach-and-cream palette on a clean
background with a soft apricot disc, a blurred ground shadow and a few tiny
sparkles. Original flat-vector illustration drawn entirely by code (Pillow,
`draw.py`) — no photo, no copied pixels, no AI-generated image, no text, no
watermark.

## Mock-judge panel (in-session, v1 frame)
Criteria in judge order — cuteness at first glance, craft, originality, fit:
- Cuteness: STRONG. Oversized glossy eyes, blush, tongue out — reads cute
  at a glance, even at 300 px.
- Craft: WEAK SPOTS. (1) Inner-ear shapes end in thin spikes poking past
  the outer ears below the cheeks. (2) Tail reads as a bent hook.
  (3) Ear tips taper to sharp points that read as thin lines.
- Originality: fair — front-facing sitting dachshund with long ears and a
  red collar is distinct from the common side-view standing dachshund
  cliparts found in research.
- Fit: STRONG. One puppy, face forward, drawn by code, no text.

## Mock-judge panel (in-session, final frame)
Re-verified after the revisions (inner ears pulled inside the head circle,
tail redrawn as an upward curl, ears widened into broad flaps, ears drawn
behind head and body):
- Cuteness: STRONG. Big glossy eyes, blush, tongue — cute at a glance,
  even at thumbnail size.
- Craft: CLEAN now. Broad floppy ears frame the face with no spikes or
  stray lines; tail curls up naturally; subject clear, warm palette,
  uncluttered background.
- Originality: fair — familiar cute-puppy ingredients, original art and
  execution; the front-facing sitting dachshund pose is uncommon.
- Fit: STRONG. One puppy, face forward, code-drawn, no text.
Gate: PNG 1024×1024, 127,952 bytes (< 1 MiB), byte-identical across runs
(`cmp` verified over two runs of `main.py`). Ship final.

## Revisions — applied
- Inner ears: pulled the bottom tips up inside the head circle so nothing
  pokes past the outer ear below the cheeks.
- Tail: redrawn as a bezier curl with the tip pointing up instead of an arc
  that read as a hook.
- Ears: widened the inner edge so the lower ear is a broad flap, not a thin
  sliver; ears drawn before head and body so only the crescents outside the
  silhouettes stay visible.
- Ear tips: first tried round caps (read as pompoms) — removed; the broad
  flap shape fixed the point on its own.
