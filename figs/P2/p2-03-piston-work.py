"""P2, Chapter 3, fig:hea-piston-work. Soda and an acid in a closed vessel and under a piston that the air holds down."""

from _p2_03 import DU_SODA, HEAT_IN, Q_OPEN, SYSTEM, W_OPEN, WATER

from chb.figlib import BACK, FULL, figure, tint

GAS = [(0.18, 0.3), (0.42, 0.72), (0.66, 0.25), (0.85, 0.6), (0.3, 0.85), (0.55, 0.45), (0.78, 0.88), (0.12, 0.62)]


def vessel(c, top):
    """The walls, the liquid and the gas of a vessel whose room for gas ends at the height top."""
    c.path([(3, 1), (7, 1), (7, 2.2), (3, 2.2)], closed=True, color=None, fill=tint(WATER, 0.7), layer=BACK)
    c.segment((3, 2.2), (7, 2.2), color=WATER, width=0.8)
    for a, b in GAS:
        c.circle((3 + 4 * a, 2.35 + (top - 2.5) * b), 0.11, width=0.5, fill="white")


def heat(c, words):
    for y in (1.3, 1.9):
        c.arrow((0.6, y), (2.75, y), color=HEAT_IN, width=1.8)
    c.label((0.6, 2.6), words, pos="right", color=HEAT_IN, gap=0)


@figure("p2-03-piston-work", size=(FULL, 2.75), panels=2, kind="drawing",
        alt="Two vessels with the same liquid and the same gas. In the closed vessel with a fixed lid 5.77 kilojoules of "
            "heat go in, and the energy of the system goes up by as much. Under a piston that can move, 6.27 kilojoules "
            "go in. The gas lifts the piston against the pressure of the air, which takes 0.50 kilojoules out as work.")
def piston_work(a, b):
    for c in (a, b):
        c.view(0, 11, 0, 8.6)
        c.label((5.0, 0.35), rf"\Delta U = +{DU_SODA:.2f}\ \mathrm{{kJ}}", pos="center", color=SYSTEM)
    vessel(a, 5.0)
    a.path([(3, 1), (7, 1), (7, 5), (3, 5)], closed=True, width=1.4)
    a.text((5.0, 5.5), "fixed lid")
    heat(a, rf"+{DU_SODA:.2f}\ \mathrm{{kJ}}")
    a.caption = "closed: no work"
    vessel(b, 6.0)
    b.path([(3, 7.6), (3, 1), (7, 1), (7, 7.6)], width=1.4)
    b.polygon([(3, 6.0), (7, 6.0), (7, 6.3), (3, 6.3)], fill="light")
    b.helper((3, 3.2), (7, 3.2))
    for x in (3.8, 5.0, 6.2):
        b.arrow((x, 7.6), (x, 6.45), color="muted", width=1.0)
    b.text((5.0, 8.1), "air", color="muted")
    b.arrow((7.6, 3.2), (7.6, 6.0), color=SYSTEM, width=1.8)
    b.label((7.8, 4.6), rf"{W_OPEN:.2f}\ \mathrm{{kJ}}", pos="right", color=SYSTEM)
    heat(b, rf"+{Q_OPEN:.2f}\ \mathrm{{kJ}}")
    b.caption = "open: the gas pushes the air"
