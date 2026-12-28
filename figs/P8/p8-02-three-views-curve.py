import math

from _p8 import ATTRACT, EDGE, GREY, REPEL, STRUT, WATER, ball, page, shaded

from chb.figlib import FULL, MARK, figure

COLOURS = "real"


@figure("p8-02-three-views-curve", size=(FULL, 2.4), kind="three-views",
        alt="Three pictures side by side. Left, a small round drop. Middle, a curved row of molecules; the two neighbours pull the "
            "middle one along the row and a little down, and an orange arrow from the inside pushes it up. Right, the symbols: "
            "Delta p equals 2 gamma over r.")
def views(c):
    page(c, FULL, 2.4)
    for x, words in ((2.0, "what you see"), (6.7, "what you think of"), (11.3, "what you write")):
        c.text((x, 0.35), STRUT + words)
    shaded(c, 2.0, 3.0, 1.1, WATER, EDGE)
    c.rounded_rect(1.75, 3.85, 2.25, 4.35, 0.02, color="ink", width=0.7)
    c.segment((2.25, 4.35), (4.5, 5.5), color="muted", width=0.4)
    c.segment((2.25, 3.85), (4.5, 1.2), color="muted", width=0.4)
    c.rounded_rect(4.5, 1.2, 8.9, 5.5, 0.05, color="ink", width=0.7)
    x0, y0, big = 6.7, 0.9, 3.2
    at = lambda a, r: (x0 + r * math.sin(math.radians(a)), y0 + r * math.cos(math.radians(a)))  # noqa: E731
    for k in range(-3, 4):
        x, y = at(12 * k, big)
        if 4.75 < x < 8.65:
            ball(c, x, y, 0.3, WATER, 0.25 if k == 0 else 0.6, edge=EDGE)
    for r, step in ((2.55, 14.8), (1.9, 19), (1.25, 30)):
        for k in range(-3, 4):
            x, y = at(step * (k + (0.5 if r > 2 else 0)), r)
            if 4.85 < x < 8.55 and y > 1.5:
                ball(c, x, y, 0.3, WATER, 0.85, edge=EDGE)
    top = at(0, big)
    for k in (-1, 1):
        a, b = at(3.5 * k, big + 0.42), at(21 * k, big + 0.5)
        c.arrow(a, b, color=ATTRACT, width=1.6, layer=MARK + 1)
    c.arrow((top[0], top[1] - 0.95), (top[0], top[1] + 0.75), color=REPEL, width=1.8, layer=MARK + 1)
    c.text((6.7, 5.1), STRUT + "outside", color=GREY)
    c.label((11.3, 3.8), r"\Delta p\,\mathrm{d}V = \gamma\,\mathrm{d}A")
    c.label((11.3, 2.7), r"\Delta p = \dfrac{2\gamma}{r}")
