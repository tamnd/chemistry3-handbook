"""B1, Chapter 5, fig:fld-anfinsen. Four states of ribonuclease on one scale: the measured fold (7RSA), and two open chains from a small simulation."""

import numpy as np
from _b1 import STRUT, page
from _b1_05 import BRIDGES, PALE, SULFUR, coil, ribonuclease, tube
from chb.figlib import FULL, figure

COLOURS = "real"
SCALE = 0.056                                             # cm for one Å
WRONG = ((26, 65), (40, 58), (72, 110), (84, 95))         # one of the 104 wrong sets
CYS = tuple(k for b in BRIDGES for k in b)
assert sorted(CYS) == sorted(k for b in WRONG for k in b) and not set(WRONG) & set(BRIDGES)


def state(c, ca, x, y, turn, tilt, pairs, width=2.2):
    """One chain with its sulfur atoms as yellow balls and its bridges as yellow bars."""
    from _b1_05 import turned
    parts = []

    def on(k):
        a, b, z = turned(ca[k - 1], turn, tilt)
        return np.array([x + SCALE * a, y + SCALE * b]), z
    for i, j in pairs:
        (p, u), (q, v) = on(i), on(j)
        parts.append((max(u, v) + 1, lambda p=p, q=q: (c.segment(p, q, color=SULFUR, width=4.2), c.segment(p, q, color="#EAB308", width=2.6))))
    for k in CYS:
        p, z = on(k)
        parts.append((z + 2, lambda p=p: c.circle(p, 0.1, n=24, fill=PALE, color=SULFUR, width=0.9)))
    tube(c, ca, x, y, turn, tilt, SCALE, width=width, extra=parts)


@figure("b1-05-anfinsen-in-four", size=(FULL, 3.35), kind="story",
        alt="Left: the native protein, a small dense coil with four yellow bridges. An arrow with the words urea and thiol leads to a large loose chain with eight single yellow balls. From there two arrows. The upper one, "
            "both taken away, leads to the native shape, marked native again. The lower one, thiol taken away but urea still there, leads to a loose chain with four bridges at wrong places. From it an arrow with the words urea away, a trace of thiol, "
            "leads up to the native shape.")
def draw(c):
    page(c, FULL, 3.35)
    at = ribonuclease()
    ca = np.array([at[k, "CA"] for k in range(1, 125)])
    state(c, ca, 1.25, 4.3, 120, 0, BRIDGES)
    state(c, coil(13), 5.85, 4.3, 0, 0, ())
    state(c, ca, 12.0, 6.5, 120, 0, BRIDGES)
    state(c, coil(2, pairs=WRONG), 11.4, 1.6, 0, 0, WRONG)
    c.text((1.25, 6.05), STRUT + "native")
    c.text((12.0, 8.1), STRUT + "native again")
    c.text((5.85, 6.35), STRUT + "opened: eight SH")
    c.text((11.4, 0.3), STRUT + "closed at random places")
    c.arrow((2.35, 4.3), (3.45, 4.3), color="ink", width=1.0)
    c.text((2.9, 4.3), STRUT + "urea,", pos="above", gap=2)
    c.text((2.9, 4.3), STRUT + "thiol", pos="below", gap=2)
    c.arrow((8.3, 5.1), (10.6, 6.3), color="ink", width=1.0)
    c.text((9.2, 6.35), STRUT + "both away")
    c.arrow((8.0, 3.4), (9.6, 2.2), color="ink", width=1.0)
    c.text((7.4, 2.0), STRUT + "thiol away,")
    c.text((7.4, 1.55), STRUT + "urea stays")
    c.arrow((12.0, 2.75), (12.0, 5.05), color="ink", width=1.0)
    c.text((11.85, 4.15), STRUT + "urea away,", pos="left", gap=0)
    c.text((11.85, 3.7), STRUT + "a trace of thiol", pos="left", gap=0)
