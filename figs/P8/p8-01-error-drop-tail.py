from _p8 import ATTRACT, GREY, REPEL, STRUT, body, page
from _p8_drop import RAIN, rain, tear

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-01-error-drop-tail", size=(FULL, 2.5), kind="drawing",
        alt="Left, a drop with a sharp tail, crossed out. Middle, the same drop with blue arrows that pull its tail down and in. Right, "
            "three real raindrops of 1, 3 and 6 millimetres: a ball, a slightly flat one, and one like a bun.")
def drop_tail(c):
    page(c, FULL, 2.5)
    body(c, tear(1.7, 2.35, 0.95, 2.35), width=1.4)
    c.segment((0.6, 1.4), (2.8, 5.0), color=REPEL, width=2.0)
    c.segment((0.6, 5.0), (2.8, 1.4), color=REPEL, width=2.0)
    body(c, tear(5.4, 2.35, 0.95, 2.35), width=1.4)
    c.arrow((5.4, 5.55), (5.4, 4.8), color=ATTRACT, width=1.8)
    for s in (-1, 1):
        c.arrow((5.4 + s * 1.05, 4.1), (5.4 + s * 0.42, 3.8), color=ATTRACT, width=1.8)
        c.arrow((5.4 + s * 0.35, 2.35), (5.4 + s * 0.8, 2.35), color=GREY, width=1.0)
    k = 0.38
    for x, (d, ratio) in zip((8.2, 9.7, 12.0), RAIN, strict=True):
        body(c, [(x + k * p, 2.6 + k * q) for p, q in rain(d, ratio)], width=1.2)
        c.text((x, 1.1), STRUT + f"{d} mm")
    for x, words in ((1.7, "wrong"), (5.4, "the edge pulls the tail in"), (10.4, "raindrops")):
        c.text((x, 0.45), STRUT + words)
