"""P1, Chapter 9, fig:bon-three-views-flame. A gas flame in three views, with the loose atoms in the middle."""

from _p1_09 import COPPER, DOWN, UP, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

LEFT, RIGHT = {"CH4": 1, "O2": 2}, {"CO2": 1, "H2O": 2}
ATOMS = {"C": 1, "H": 4, "O": 4}
BLUE = "#3B82F6"


def flame(c, x, y, h):
    """One small flame of the burner, with its foot at (x, y)."""
    for k, colour in ((1.0, tint(BLUE, 0.55)), (0.5, tint(BLUE, 0.1))):
        c.polygon([(x - 0.42 * k, y), (x - 0.46 * k, y + 0.35 * h * k), (x, y + h * k), (x + 0.46 * k, y + 0.35 * h * k),
                   (x + 0.42 * k, y)], fill=colour, color="none", width=0)


@figure("p1-09-three-views-flame", size=(FULL, 2.5), panels=3, kind="three-views",
        alt="Three views of a gas flame. What you see: a pot over a ring of blue flames. What the particles do: one methane "
            "and two oxygen molecules at the top, nine loose atoms in the middle, one carbon dioxide and two water "
            "molecules at the bottom. What the symbols say: the equation, the cost of 2660 kJ and the pay of 3462 kJ.")
def three_views_flame(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.4)
    ch.conserved(LEFT, RIGHT)
    ch.conserved(LEFT, ATOMS)
    # the stove
    see.polygon([(2.2, 5.0), (7.8, 5.0), (7.8, 8.4), (2.2, 8.4)], fill=tint(COPPER, 0.35), width=1.0)
    see.segment((1.9, 8.4), (8.1, 8.4), width=2.0)
    for s in (-1, 1):
        see.segment((5 + s * 2.8, 7.6), (5 + s * 3.7, 7.6), width=2.4)
        see.segment((5 + s * 3.4, 1.6), (5 + s * 3.4, 4.9), width=1.6)
    see.segment((1.2, 4.9), (8.8, 4.9), width=1.6)
    see.polygon([(2.9, 1.9), (7.1, 1.9), (6.6, 2.7), (3.4, 2.7)], fill="light", width=0.9)
    for k in range(6):
        flame(see, 3.5 + 0.6 * k, 2.75, 1.7)
    see.segment((0.8, 1.6), (9.2, 1.6), width=1.0)
    # the particles
    for x, name in ((2.0, "CH4"), (5.3, "O2"), (8.2, "O2")):
        ch.molecule(do, (x, 8.7), name, r=0.62)
    for k, name in enumerate("HOHCOHOHO"):
        el.atom(do, (1.15 + 0.96 * k, 5.2 + (0.55 if k % 2 else -0.55)), name, r=0.62 * (0.7 if name == "H" else 1), show="mark")
    for x, name in ((2.1, "CO2"), (5.6, "H2O"), (8.3, "H2O")):
        ch.molecule(do, (x, 1.7), name, r=0.62)
    do.arrow((5, 7.6), (5, 6.75), color=el.role("heat in"), width=1.8)
    do.arrow((5, 3.75), (5, 2.9), color=el.role("heat out"), width=1.8)
    # the symbols
    left, right = ch.equation(LEFT, RIGHT, arrow="\\to").split("\\to")
    symbols.label((5, 8.7), left, pos="center")
    symbols.label((5, 5.2), r"\mathrm{C} + 4\,\mathrm{H} + 4\,\mathrm{O}", pos="center")
    symbols.label((5, 1.7), right, pos="center")
    symbols.arrow((2.6, 7.7), (2.6, 6.2), color=el.role("heat in"), width=1.8)
    symbols.arrow((2.6, 4.2), (2.6, 2.7), color=el.role("heat out"), width=1.8)
    symbols.text((2.9, 6.95), f"cost {UP:.0f} kJ", pos="right", color=el.role("heat in"))
    symbols.text((2.9, 3.45), f"pay {DOWN:.0f} kJ", pos="right", color=el.role("heat out"))
