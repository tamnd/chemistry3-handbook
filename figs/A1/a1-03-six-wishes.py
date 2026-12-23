"""A1, Chapter 3, fig:std-wishes. The six wishes for a primary standard as six small pictures in two rows."""

from _a1_03 import POWDER, SALT, SHADE, STRUT, clock, flask, heap, page, tint, weight

from chb.figlib import FULL, figure

NAMES = ("pure", "a known formula", "still in the air", "heavy", "soluble", "one reaction")


@figure("a1-03-six-wishes", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Six tiles in two rows. Upper row, the amount is true: pure, with equal dots; a known formula, KHC8H4O4; still in the air, a heap of powder under a clock. Lower "
            "row, the work is easy and the error is small: heavy, a large weight; soluble, a flask; one reaction, one to one.")
def wishes(c):
    page(c, FULL, 2.3)
    for j, (ink, head) in enumerate(((SALT, "the amount is true"), ("#B45309", "easy work, small error"))):
        y = 3.05 - 2.95 * j
        c.text((0.1, y + 2.62), STRUT + head, pos="right", color=ink)
        for i in range(3):
            x = 0.1 + 4.5 * i
            c.rounded_rect(x, y, x + 4.25, y + 2.35, 0.14, fill=tint(ink, 0.93), color=ink, width=0.9)
            c.text((x + 2.12, y + 0.32), STRUT + NAMES[3 * j + i])
    for i in range(7):
        for j in range(4):
            c.circle((1.27 + 0.32 * i, 3.98 + 0.32 * j), 0.12, n=20, fill=tint(SALT, 0.6), color=SALT, width=0.7)
    c.text((6.72, 4.45), "$\\mathrm{K\\,H\\,C_8\\,H_4\\,O_4}$")
    heap(c, 10.45, 3.75, 1.5, 0.75, seed=1)
    c.text((11.42, 4.1), "$=$")
    heap(c, 12.4, 3.75, 1.5, 0.75, seed=1)
    clock(c, 11.42, 4.9, 0.38, hand=300)
    weight(c, 2.75, 0.75, 1.55)
    weight(c, 1.55, 0.75, 0.6)
    c.text((2.05, 1.05), "$<$")
    flask(c, 6.72, 0.72, 1.6, fill="#D8EAF3", level=0.55)
    for a, b in ((-0.3, 0.95), (0.0, 1.05), (0.28, 0.92), (-0.15, 1.2), (0.2, 1.22)):
        c.circle((6.72 + a, b), 0.045, n=10, fill=POWDER, color=SHADE, width=0.6)
    for k in range(3):
        a = 1.0 + 0.45 * k
        c.circle((10.6, a), 0.15, n=24, fill=tint("#B45309", 0.55), color="#B45309", width=0.8)
        c.circle((12.25, a), 0.15, n=24, fill=tint(SALT, 0.55), color=SALT, width=0.8)
        c.segment((10.85, a), (12.0, a), color="ink", width=0.9)
