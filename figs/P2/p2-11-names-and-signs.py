"""P2, Chapter 11, fig:ele-names-and-signs. A cell of a car battery gives current and takes it back: signs and names."""

from _p2_11 import ELECTRON, electron, glass, liquid, plate
from _p2_11_table import E0, HALVES, gibbs

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

# lead sulfate on lead: PbSO4 + 2 e- -> Pb + SO4^2-; with the other plate this is the cell of a car battery
F = 96485.33212
E_LEAD = -1000 * (gibbs({"Pb(cr)": 1, "SO4^2-(aq)": 1}) - gibbs({"PbSO4(cr)": 1})) / (2 * F)
assert round(E0["PbO2"] - E_LEAD, 2) == 2.04 and HALVES["PbO2"][0] == 2

LEAD, OXIDE = "#7B8794", "#4A2E1E"


def cell(c, x0, box, left, right, way):
    liquid(c, x0, 0, x0 + 4.6, 2.1, "#8895A1", 0.88)
    glass(c, x0, 0, x0 + 4.6, 2.5)
    plate(c, x0 + 0.7, 0.3, x0 + 1.15, 3.0, LEAD)
    plate(c, x0 + 3.45, 0.3, x0 + 3.9, 3.0, OXIDE)
    a, b, m, top = x0 + 0.92, x0 + 3.68, x0 + 2.3, 3.9
    if box == "lamp":
        pl.wire(c, [(a, 3.0), (a, top), (m - 0.42, top)])
        pl.wire(c, [(m + 0.42, top), (b, top), (b, 3.0)])
        c.circle((m, top), 0.42, width=0.9, fill="#FFF3C4")
        for s in (1, -1):
            c.segment((m - 0.29, top - 0.29 * s), (m + 0.29, top + 0.29 * s), width=0.8)
    else:
        pl.wire(c, [(a, 3.0), (a, top), (m - 0.95, top)])
        pl.wire(c, [(m + 0.95, top), (b, top), (b, 3.0)])
        c.rounded_rect(m - 0.95, top - 0.36, m + 0.95, top + 0.36, 0.1, width=0.9, fill="white")
        c.text((m, top), "charger")
    for x in (a, b):
        up = (x == a) == (way > 0)
        d = -1 if x == a else 1
        electron(c, (x + 0.35 * d, 3.45), 0.16)
        y0, y1 = (3.2, 3.75) if up else (3.7, 3.15)
        c.arrow((x + 0.72 * d, y0), (x + 0.72 * d, y1), color=ELECTRON, width=1.1)
    for x, sign, names in ((x0, "−", left), (x0 + 4.6, "+", right)):
        side, d = ("left", -0.3) if x == x0 else ("right", 0.3)
        c.text((x + d, 2.2), f"{sign} pole", pos=side, gap=0)
        c.text((x + d, 1.65), names[0], pos=side, gap=0)
        c.text((x + d, 1.1), names[1], pos=side, gap=0)
    c.text((x0 + 0.92, -0.4), "Pb")
    c.text((x0 + 3.68, -0.4), "PbO$_2$")


@figure("p2-11-names-and-signs", size=(FULL, 2.4), kind="apparatus",
        alt="One cell of a car battery, two times, with a plate of lead on the left and a plate of lead dioxide on the "
            "right. On the left it lights a lamp: electrons leave the lead, which is the minus pole and the anode. On the "
            "right a charger pushes electrons into the lead. The lead is still the minus pole, and now it is the cathode.")
def names_and_signs(c):
    cell(c, 0, "lamp", ("anode", "gives"), ("cathode", "takes"), 1)
    cell(c, 11.2, "charger", ("cathode", "takes"), ("anode", "gives"), -1)
