"""E1, Chapter 3, fig:tee-erosion. Decay under the film in corners, and erosion on the open faces."""

from _e1 import page, tint
from _e1_03 import ACID, FILM, STRUT, WATER, smooth, tooth

from chb.figlib import FULL, figure


@figure("e1-03-erosion-or-decay", size=(FULL, 2.4), kind="drawing",
        alt="A tooth twice. Left, green film sits in the groove at the top and at the neck, with red arrows into the tooth there. Right, a blue drink runs over the whole crown, "
            "with red arrows at all open faces.")
def two(c):
    page(c, FULL, 2.4)
    for x, t in ((3.2, "(a) decay: acid made under the film"), (10.1, "(b) erosion: acid from a drink")):
        c.text((x, 5.65), STRUT + t)
        tooth(c, x, 2.5, 0.9, gum=x < 5, inside=False)
    x, y, s = 3.2, 2.5, 0.9
    spots = (((-0.36, 2.52), (0.0, 2.26), (0.36, 2.52), (0.0, 2.42)), ((-1.02, 0.12), (-1.2, 0.62), (-1.42, 0.55), (-1.26, 0.2)), ((1.02, 0.12), (1.2, 0.62), (1.42, 0.55), (1.26, 0.2)))
    for sp in spots:
        c.path([(x + s * u, y + s * v) for u, v in sp], closed=True, color=FILM, width=0.8, fill=tint(FILM, 0.4))
    for p, q in (((0, 2.75), (0, 1.75)), ((-1.75, 0.62), (-0.85, 0.42)), ((1.75, 0.62), (0.85, 0.42))):
        c.arrow((x + s * p[0], y + s * p[1]), (x + s * q[0], y + s * q[1]), color=ACID, width=1.6)
    c.text((5.35, 4.2), STRUT + "film")
    c.path([(5.05, 4.05), (3.4, 4.72)], color="muted", width=0.7)
    c.path([(5.35, 3.95), (4.52, 2.95)], color="muted", width=0.7)
    x = 10.1
    run = [(-1.35, 0.25), (-1.5, 0.9), (-1.45, 1.8), (-1.15, 2.6), (-0.6, 2.86), (-0.2, 2.62), (0.0, 2.48), (0.2, 2.62), (0.6, 2.86), (1.15, 2.6), (1.45, 1.8), (1.5, 0.9), (1.35, 0.25)]
    c.path(smooth([(x + s * u, y + s * v) for u, v in run]), color=WATER, width=4.0)
    for p, q in (((-1.95, 0.9), (-1.0, 0.9)), ((-1.75, 1.95), (-0.9, 1.75)), ((-0.85, 3.05), (-0.55, 2.15)), ((0.85, 3.05), (0.55, 2.15)), ((1.75, 1.95), (0.9, 1.75)), ((1.95, 0.9), (1.0, 0.9))):
        c.arrow((x + s * p[0], y + s * p[1]), (x + s * q[0], y + s * q[1]), color=ACID, width=1.6)
