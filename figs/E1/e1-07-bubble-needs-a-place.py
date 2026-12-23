"""E1, Chapter 7, fig:bak-bubble-needs-a-place. A hollow fibre, a scratch and a lump of sugar as places where bubbles start, as a scheme."""

from _e1_07 import CRUST, STARCH, WATER, page

from chb.figlib import BACK, FILL, FULL, figure, tint

H = 2.35


def drink(c, words):
    page(c, FULL / 3 - 0.13, H)
    c.path([(0.1, 0.9), (4.14, 0.9), (4.14, 5.1), (0.1, 5.1)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    c.text((2.12, 5.55), words)


def ball(c, x, y, r):
    c.circle((x, y), r, n=48, color="muted", width=0.7, fill="white", layer=FILL)


@figure("e1-07-bubble-needs-a-place", size=(FULL, H), panels=3, kind="drawing",
        alt="Three pictures. In a hollow fibre lies a pocket of gas, and bubbles leave its open end. A scratch in the glass holds a pocket of gas, and a string of bubbles "
            "climbs from it. Between the grains of a lump of sugar are many pockets, and many small bubbles climb.")
def bubble_needs_a_place(a, b, d):
    drink(a, "a hollow fibre")
    a.path([(0.5, 1.2), (2.0, 2.7), (2.3, 2.4), (0.8, 0.9)], closed=True, color=CRUST, width=1.0, fill=tint(CRUST, 0.75))
    a.path([(1.0, 1.55), (2.0, 2.55), (2.15, 2.4), (1.15, 1.4)], closed=True, color=None, fill="white", layer=FILL + 1)
    for y, r in ((2.75, 0.13), (3.35, 0.16), (4.05, 0.2), (4.8, 0.24)):
        ball(a, 2.3, y, r)
    a.text((2.5, 1.5), "gas inside", pos="right", gap=0)
    a.segment((2.45, 1.55), (1.6, 1.95), width=0.7)
    drink(b, "a scratch")
    b.path([(0.1, 0.9), (0.1, 1.7), (1.85, 1.7), (2.12, 1.15), (2.39, 1.7), (4.14, 1.7), (4.14, 0.9)], closed=True, color="ink", width=0.9, fill="light")
    b.path([(1.94, 1.52), (2.12, 1.15), (2.3, 1.52)], closed=True, color=None, fill="white", layer=FILL + 1)
    b.text((0.75, 1.3), "glass")
    for y, r in ((1.68, 0.14), (2.3, 0.16), (3.05, 0.2), (3.95, 0.24), (4.8, 0.27)):
        ball(b, 2.12, y, r)
    drink(d, "a lump of sugar")
    s = 0.62
    for i in range(4):
        for j in range(2):
            x, y = 0.75 + s * 1.1 * i + 0.12 * (j % 2), 0.95 + s * 1.08 * j
            d.path([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], closed=True, color=STARCH, width=0.9, fill=tint(STARCH, 0.8))
    for x, y, r in ((0.95, 2.5, 0.12), (1.5, 2.6, 0.13), (2.2, 2.45, 0.11), (2.9, 2.55, 0.13), (3.4, 2.4, 0.1), (1.1, 3.2, 0.15), (1.8, 3.4, 0.16), (2.6, 3.3, 0.15), (3.2, 3.2, 0.14),
                    (0.9, 4.2, 0.18), (1.9, 4.4, 0.2), (2.75, 4.2, 0.18), (3.5, 4.4, 0.19)):
        ball(d, x, y, r)
