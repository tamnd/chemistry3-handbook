"""P2, Chapter 4, fig:why-four-cases. The Gibbs energy of four reactions against the temperature, one for each case."""

from _p2_04 import AMMONIA, LIME, OZONE, PEROXIDE, gibbs, turn

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import chem as ch

ch.conserved({"H2O2": 2}, {"H2O": 2, "O2": 1})
ch.conserved({"CaCO3": 1}, {"CaO": 1, "CO2": 1})
ch.conserved({"N2": 1, "H2": 3}, {"NH3": 2})
ch.conserved({"O2": 3}, {"O3": 2})
W, H, END = 5.0, 1.75, 1500
CASES = ((PEROXIDE, r"\mathrm{H_2O_2 \rightarrow H_2O + \tfrac{1}{2}\,O_2}", "runs at each temperature", 0, 0),
         (LIME, r"\mathrm{CaCO_3 \rightarrow CaO + CO_2}", "runs when it is hot", 1, 0),
         (AMMONIA, r"\mathrm{N_2 + 3\,H_2 \rightarrow 2\,NH_3}", "runs when it is cold", 0, 1),
         (OZONE, r"\mathrm{3\,O_2 \rightarrow 2\,O_3}", "does not run by itself", 1, 1))


@figure("p2-04-four-cases", size=(FULL, 3.6), kind="graph", aspect="equal",
        alt="Four small graphs of the Gibbs energy against the temperature from 0 to 1500 kelvin. Hydrogen peroxide: the line "
            "starts below zero and falls. Limestone: it starts above zero, falls and crosses at 1110 kelvin. Ammonia: it starts "
            "below zero, rises and crosses at 464 kelvin. Ozone: it starts above zero and rises.")
def four_cases(c):
    for terms, words, verdict, i, j in CASES:
        x0, y0 = 6.4 * i, -4.55 * j
        g = [gibbs(terms, t)[2] for t in (0, END)]
        k = 0.88 * H / max(abs(v) for v in g)
        c.polygon([(x0, y0 - H), (x0 + W, y0 - H), (x0 + W, y0), (x0, y0)], fill=tint("accent", 0.86), color=None, layer=BACK)
        c.segment((x0, y0 - H), (x0, y0 + H), width=0.7)
        c.segment((x0, y0), (x0 + W, y0), width=0.7)
        c.segment((x0, y0 + k * g[0]), (x0 + W, y0 + k * g[1]), color="accent", width=1.6)
        c.text((x0 - 0.12, y0), "0", pos="left")
        c.label((x0 + W / 2, y0 + H + 0.2), words, pos="above")
        t = turn(terms)
        if 0 < t < END:
            c.point((x0 + W * t / END, y0), r=2.4)
            c.text((x0 + W * t / END, y0), f"{t:.0f} K", pos="above right" if g[0] > 0 else "below right", gap=3)
        if terms is AMMONIA:
            c.text((x0 + 0.15, y0 + 0.6 * H), verdict, pos="right", gap=0, color="muted")
        else:
            c.text((x0 + W - 0.1, y0 + (0.72 if g[0] < 0 else -0.72) * H), verdict, pos="left", gap=0, color="muted")
    c.label((-0.2, H - 0.05), r"\Delta G^\circ", pos="left")
    c.label((6.4 + W + 0.05, -4.55), "T", pos="right")
