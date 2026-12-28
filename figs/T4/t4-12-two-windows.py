"""T4, Chapter 12, Section 2. The windows of 1923 and 1966 on a map of temperature and pressure."""

import math

from _t4_12 import BACK, ENERGY, FULL, GREY, RIGHT, constant, figure, page, plot, rect, says, tint, words

ATM = 1.01325
H = 3.4


def pressure(share, celsius):
    """The pressure in bar at which this share of the carbon is methanol at equilibrium."""
    x = share
    return math.sqrt(x * (3 - 2 * x) ** 2 / ((1 - x) * (2 - 2 * x) ** 2) / constant("methanol", celsius))


@figure("t4-12-two-windows", size=(FULL, H), kind="phase-map",
        alt="A map with the temperature from 150 to 450 degrees Celsius to the right and the pressure from 10 to 500 bar upwards, each step of the scale ten times. Three rising lines join points with the same share of methanol, 20, 50 and 80 percent. The box of 1923 lies at 300 to 400 degrees and 250 to 350 atmospheres. The box of 1966 lies at 250 degrees and 50 to 100 atmospheres. The line of 50 percent goes through both.")
def way(c):
    page(c, FULL, H)
    lg = math.log10
    at = plot(c, (1.5, 1.2, 11.6, 7.2), (150, 450), (1, lg(500)), (150, 200, 250, 300, 350, 400, 450), [lg(p) for p in (10, 20, 50, 100, 200, 500)], "temperature, °C", "pressure, bar", True, ytick=lambda v: f"{10 ** v:.0f}")
    for share, dash in ((0.2, "dotted"), (0.5, "solid"), (0.8, "dashed")):
        pts = [(t, pressure(share, t)) for t in range(150, 451)]
        pts = [(t, p) for t, p in pts if 10 <= p <= 500]
        c.path([at(t, lg(p)) for t, p in pts], color=GREY, width=1.6, dash=dash)
        t = {0.2: 330, 0.5: 215, 0.8: 185}[share]
        q = at(t, lg(pressure(share, t)))
        words(c, q[0] + (0.1 if share == 0.2 else -0.05), q[1] + (-0.3 if share == 0.2 else 0.25), rf"{100 * share:.0f} \%", colour="mutedtext", halo=True, pos="right" if share == 0.2 else "left")
    for (t0, t1, p0, p1), ink, name, where in (((300, 400, 250, 350), ENERGY, "1923", (0, 0.42)), ((241, 259, 50, 100), RIGHT, "1966", (0.85, -0.2))):
        a, b = at(t0, lg(p0 * ATM)), at(t1, lg(p1 * ATM))
        rect(c, *a, *b, colour=ink, width=1.8, fill=tint(ink, 0.7), layer=BACK)
        rect(c, *a, *b, colour=ink, width=1.8)
        words(c, (a[0] + b[0]) / 2 + where[0], (b[1] + where[1]) if name == "1923" else (a[1] + b[1]) / 2 + where[1], name, colour=ink, halo=True)
    words(c, 11.75, 6.9, ["share in", "methanol"], pos="right", colour="mutedtext")
    says(c, 13.3, 8.2, "computed lines, for ideal gases")
