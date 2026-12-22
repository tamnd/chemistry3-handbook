"""P2, Chapter 11, fig:ele-circuit-of-charge. One loop, two carriers, and two places where they change."""

from _p2_11 import BLUE, COPPER, ELECTRON, ZINC, electron, plate

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import elements as el

COLOURS = "real"         # metals, solutions and an indicator: no other colours in dark mode


@figure("p2-11-circuit-of-charge", size=(FULL, 2.7), kind="drawing",
        alt="A closed loop. In the upper half, the wire, electrons go to the right. In the lower half, the liquid, "
            "plus ions go to the right and minus ions to the left. On the left at the zinc, and on the right at the "
            "copper, the carrier changes. The current, counted as plus charge, goes round the loop: to the left in the "
            "wire and to the right in the liquid. A note says that each second the same charge goes through every cut.")
def loop(c):
    x0, x1, y0, y1 = 0.0, 9.0, 0.0, 3.4
    c.path([(x0, y0 - 0.5), (x1, y0 - 0.5), (x1, y0 + 0.75), (x0, y0 + 0.75)], closed=True, color=None, fill=tint(BLUE, 0.86), layer=BACK)
    plate(c, x0 - 0.45, y0 - 0.5, x0, 2.0, ZINC)
    plate(c, x1, y0 - 0.5, x1 + 0.45, 2.0, COPPER)
    c.path([(x0 - 0.22, 2.0), (x0 - 0.22, y1), (x1 + 0.22, y1), (x1 + 0.22, 2.0)], width=1.0)
    for x in (1.2, 2.4, 3.6, 4.8, 6.0, 7.2):
        electron(c, (x, y1), 0.17)
        c.arrow((x + 0.25, y1), (x + 0.75, y1), color=ELECTRON, width=1.1)
    for x in (0.9, 3.4, 5.9):
        el.atom(c, (x, 0.35), "K", r=0.25, charge=1)
        c.arrow((x + 0.32, 0.35), (x + 0.95, 0.35), width=0.9)
    for x in (2.9, 5.4, 7.9):
        c.circle((x, -0.2), 0.2, width=0.6, fill="white")
        c.text((x, -0.2), "$-$")
        c.arrow((x - 0.28, -0.2), (x - 0.9, -0.2), width=0.9)
    c.text((4.5, y1 + 0.5), "in the metal: electrons")
    c.text((4.5, -0.9), "in the water: ions, plus and minus")
    c.path([(6.6, 2.7), (2.4, 2.7), (2.0, 2.35), (2.0, 1.75), (2.4, 1.4), (6.6, 1.4)], width=1.1, arrow="->", smooth=False)
    c.label((4.5, 2.05), "I", pos="center")
    c.text((x0 - 0.65, 1.2), "zinc gives", pos="left", gap=0)
    c.text((x0 - 0.65, 0.75), "electrons to", pos="left", gap=0)
    c.text((x0 - 0.65, 0.3), "the metal", pos="left", gap=0)
    c.text((x1 + 0.65, 1.2), "copper ions", pos="right", gap=0)
    c.text((x1 + 0.65, 0.75), "take them", pos="right", gap=0)
    c.text((x1 + 0.65, 0.3), "at the face", pos="right", gap=0)
