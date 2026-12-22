"""P2, Chapter 3, fig:hea-formation-route. Methane burns by way of the elements: each atom of the start is at the end."""

from _p2_03 import HEAT_IN, HEAT_OUT, SYSTEM

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

START = {"CH4": 1, "O2": 2}
MIDDLE = {"C": 1, "H2": 2, "O2": 2}
END = {"CO2": 1, "H2O": 2}
ch.conserved(START, MIDDLE)
ch.conserved(MIDDLE, END)
R = 0.42


WIDTH = {"CH4": 2.0, "O2": 1.5, "C": 0.84, "H2": 1.12, "CO2": 2.15, "H2O": 1.5}
GAP = 0.32


def group(c, x, y, names):
    """Molecules in a row with equal gaps between them, the middle of the row at x."""
    at = x - (sum(WIDTH[n] for n in names) + GAP * (len(names) - 1)) / 2
    for name in names:
        ch.molecule(c, (at + WIDTH[name] / 2, y), name, r=R, show="symbol")
        at += WIDTH[name] + GAP


@figure("p2-03-formation-route", size=(FULL, 2.95), kind="particles",
        alt="Three frames. Lower left the start: one methane molecule and two oxygen molecules. Above in the middle the elements: "
            "one carbon atom, two hydrogen molecules and the same two oxygen molecules. Lower right the end: one carbon dioxide "
            "and two water molecules. An arrow leads up from the start to the elements, one down from the elements to the end, "
            "and one straight from the start to the end.")
def formation_route(c):
    w, h, mid = 6.6, 2.0, 8.6
    for x0, x1, y in ((0, w, 0), (mid - 4.0, mid + 4.0, 4.2), (17.2 - w, 17.2, 0)):
        c.rounded_rect(x0, y, x1, y + h, 0.15, color=SYSTEM, width=0.9)
    left, right = w / 2, 17.2 - w / 2
    group(c, left, 1.0, ("CH4", "O2", "O2"))
    group(c, mid, 5.2, ("C", "H2", "H2", "O2", "O2"))
    group(c, right, 1.0, ("CO2", "H2O", "H2O"))
    c.text((left, -0.45), "what burns", pos="center")
    c.text((mid, 6.65), "the elements", pos="center")
    c.text((right, -0.45), "what comes out", pos="center")
    c.arrow((w + 0.25, 1.0), (17.2 - w - 0.25, 1.0), width=1.2)
    c.label((mid, 1.4), r"\Delta H^\circ", pos="center")
    c.arrow((left, h + 0.2), (mid - 4.2, 5.0), color=HEAT_IN, width=1.2)
    c.text((left - 0.1, 4.0), "take apart", pos="left", color=HEAT_IN)
    c.arrow((mid + 4.2, 5.0), (right, h + 0.2), color=HEAT_OUT, width=1.2)
    c.text((right + 0.1, 4.0), "put together", pos="right", color=HEAT_OUT)
