"""P1, Chapter 10, fig:lew-summary-three-views. Carbon dioxide against quartz: small closed molecules and an endless net."""

import numpy as np
from _p1_10 import CO2, Inset, draw

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch
from chb.figlib import elements as el
from chb.figlib import molecules as m

SAND = "#E9E2D0"
TOP, LOW = 7.4, 2.65                       # the heights of the gas and of the stone


def crystal(c, x, y, h, w, lean=0.0):
    """One crystal of quartz: a prism with a pointed end."""
    a, b, d = np.array([x - w, y]), np.array([x + w, y]), np.array([lean, h])
    top = np.array([x + 1.35 * lean, y + 1.35 * h])
    c.polygon([a, b, b + d, top, a + d], fill=SAND, width=0.9)
    for p in (np.array([x - 0.3 * w, y]), np.array([x + 0.45 * w, y])):
        c.segment(p, p + d, width=0.5)
        c.segment(p + d, top, width=0.5)
    c.segment(a + d, b + d, width=0.5)


@figure("p1-10-summary-three-views", size=(FULL, 3.0), panels=3, kind="three-views",
        alt="Two substances in three views. Above, carbon dioxide: bubbles that rise in water; single molecules of three atoms, far "
            "apart; O, double line, C, double line, O. Below, quartz: a group of pale pointed crystals; a net of silicon and oxygen "
            "atoms that goes on beyond the edge; Si with single lines to four O, and the lines go on.")
def summary_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.6)
    see.polygon([(3.0, 5.4), (7.0, 5.4), (7.3, 8.6), (2.7, 8.6)], fill=tint("#7DB7DE", 0.7), color="none", width=0)
    see.path([(2.55, 9.6), (3.0, 5.4), (7.0, 5.4), (7.45, 9.6)], width=1.3)
    rng = np.random.default_rng(5)
    for _ in range(26):
        y = rng.uniform(5.7, 8.4)
        see.circle((5 + rng.uniform(-1, 1) * (1.7 + 0.08 * (y - 5.4)), y), 0.08 + 0.03 * (y - 5.4), color="#4B8DB8", width=0.7, fill="white")
    crystal(see, 3.1, 0.6, 1.6, 0.6, -0.5)
    crystal(see, 7.0, 0.6, 1.3, 0.55, 0.55)
    crystal(see, 4.9, 0.4, 2.6, 0.85, 0.1)
    for x, y, a in ((2.0, 8.9, 25), (7.6, 8.9, -30), (4.8, 7.2, 70), (8.0, 6.0, 10), (1.9, 6.4, -45)):
        ch.molecule(do, (x, y), "CO2", r=0.5, turn=a, show="none")
    step, o = 1.9, np.array([3.1, 1.8])
    for i in range(3):
        for j in range(2):
            p = o + step * np.array([i, j])
            for d in np.array([(1, 0), (0, 1), (-1, 0), (0, -1)]):
                q = p + step / 2 * d
                do.segment(p, p + 0.8 * step * d if not (0 <= i + d[0] < 3 and 0 <= j + d[1] < 2) else q, width=1.2)
    for i in range(3):
        for j in range(2):
            p = o + step * np.array([i, j])
            for d in np.array([(1, 0), (0, 1), (-1, 0), (0, -1)]):
                el.atom(do, p + step / 2 * d, "O", r=0.36, show="none")
            el.atom(do, p, "Si", r=0.5, show="none")
    draw(Inset(symbols, (2.62, TOP + 0.3)), CO2)
    ink = Inset(symbols, (5.0, LOW + 0.1))
    si = m._letters(ink, np.zeros(2), "Si")
    for a, t in enumerate((0, 90, 180, 270)):
        u = m._turn(t)
        p = 0.68 * u
        box = m._letters(ink, p, "O")
        ink.segment(m._leave(np.zeros(2), p, si) * u, p - m._leave(p, np.zeros(2), box) * u, width=m.LINE)
        ink.segment(p + m._leave(p, 2 * p, box) * u, 1.0 * u if a % 2 else 1.25 * u, width=m.LINE, dash="dashed", color="muted")
