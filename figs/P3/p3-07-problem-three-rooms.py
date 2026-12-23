"""P3, Chapter 7, fig:pot-problem-three-rooms. Three rooms in a row and one substance."""

from _p3 import page
from _p3_07 import GIBBS, minus, words

from chb.figlib import WIDE, figure

COLOURS = "real"
ROOMS = (-2.0, -3.5, -1.0)


@figure("p3-07-problem-three-rooms", size=(WIDE, 2.5), kind="energy-profile",
        alt="Three rooms in a row with doors between them. The chemical potential of the substance is minus 2.0 kJ/mol in room 1, minus "
            "3.5 in room 2 and minus 1.0 in room 3.")
def rooms3(c):
    page(c, WIDE, 2.5)
    top, k, x0, w = 5.6, 1.05, 1.5, 3.0
    c.arrow((0.95, 1.1), (0.95, top + 0.2), color=GIBBS, width=0.9)
    c.text((0.95, top + 0.2), "$\\mu$ in kJ/mol", pos="above right", color=GIBBS, gap=1)
    for v in (0, -1, -2, -3, -4):
        c.segment((0.85, top - 0.2 + k * v), (0.95, top - 0.2 + k * v), color=GIBBS, width=0.8)
        c.text((0.85, top - 0.2 + k * v), minus(v, 0) if v else "0", pos="left", size="footnotesize", gap=2)
    c.path([(x0, top), (x0, 0.95), (x0 + 3 * w, 0.95), (x0 + 3 * w, top)], width=1.2)
    for j, v in enumerate(ROOMS):
        x = x0 + w * j
        if j:
            c.segment((x, 0.95), (x, 1.5), width=1.8)
            c.segment((x, 2.0), (x, top), width=1.8)
        y = top - 0.2 + k * v
        c.segment((x + 0.4, y), (x + w - 0.4, y), color=GIBBS, width=2.4)
        c.text((x + w / 2, y), minus(v, 1), pos="above", gap=3)
        words(c, (x + w / 2, 0.55), f"room {j + 1}")
