"""Write the product-photo prompt formula entry to entry.txt.

The entry is one reusable fill-in formula for turning any small product
into a studio-quality e-commerce photo, plus one filled example. Every
photography decision is a slot with concrete options a lay seller can
pick without guessing: product, surface, background, lighting, angle,
lens, and style, with framing and negative constraints locked in the tail.
"""

import os

# Fixer note: entry text unchanged; this line only marks a second revision.

ENTRY = (
    "FORMULA (pick one per slot): Studio photo of "
    "[PRODUCT: name+material+size+color+finish] on "
    "[SURFACE: acrylic/linen/wet slate], "
    "[BACKGROUND: seamless white sweep/beige gradient], "
    "[LIGHTING: softbox 45° left + bounce right, soft shadow right], "
    "[ANGLE: eye-level/45° three-quarter/flat-lay 90°], "
    "[LENS: 85mm f/8/100mm macro f/5.6], "
    "[STYLE: catalog/lifestyle]; 1:1, fills 70% of frame, centered, "
    "blank label to camera, true color; no hands/props/glare/extras.\n"
    "EXAMPLE: Studio photo of 30ml amber glass serum bottle, black "
    "dropper cap, on wet slate, seamless white sweep, softbox 45° left "
    "+ bounce right, soft shadow right, eye-level, 85mm f/8, catalog "
    "style; 1:1, fills 70% of frame, centered, blank label to camera, "
    "true color; no hands/props/glare/extras."
)


def main():
    if os.path.isdir("/output"):
        path = os.path.join("/output", "entry.txt")
    else:
        path = os.path.join(os.getcwd(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
