"""F3, Chapter 6, fig:prp-lab-fold. A sheet of 30 cm by 30 cm, folded six times across its longer side."""

from _f3_06 import READ, block

from chb.figlib import FULL, figure

SIZES = [(30, 30)]
for _ in range(6):
    w, h = SIZES[-1]
    SIZES.append((w / 2, h) if w >= h else (w, h / 2))
assert SIZES[-1] == (3.75, 3.75)


@figure("f3-06-lab-fold", size=(FULL * 0.95, 1.75), kind="drawing",
        alt="Seven rectangles in a row on one line, from a square of 30 centimetres to a square of 3.75 centimetres. Below them the numbers of layers: 1, 2, 4, 8, "
            "16, 32, 64.")
def lab_fold(c):
    x, k = 0.0, 0.1
    for i, (w, h) in enumerate(SIZES):
        block(c, x, 0, k * w, k * h, READ, light=0.85 - 0.11 * i)
        c.text((x + k * w / 2, -0.32), str(2 ** i))
        x += k * w + 0.75
    c.text((-0.15, 1.5), "30 cm", pos="left", gap=0, color="muted")
    c.text((x - 0.6, 0.19), "3.75 cm", pos="right", gap=0, color="muted")
    c.text((-0.15, -0.32), "layers", pos="left", gap=0, color="muted")
