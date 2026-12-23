"""P4, Chapter 1, fig:rat-three-views-tablet. The tablet as a cup on a scale, as particles, and as a curve of the mass."""

from _p4_01 import FORMED, FULL, MASS1, cup, frame, page

from chb.figlib import figure
from chb.figlib import particles as pt

R = 0.2
HCO3 = {"HCO3-": [("C", 0.0, 0.0), ("O", -0.62, -0.42), ("O", 0.62, -0.42), ("O", 0.0, 0.76), ("H", 0.55, 1.12)]}
BEFORE, AFTER = {"H+": 3, "HCO3-": 3}, {"CO2": 3, "H2O": 3}


@figure("p4-01-three-views-tablet", size=(FULL, 2.3), kind="three-views",
        alt="Three pictures side by side. What you see: a cup on a scale with a tablet and bubbles. What the particles do: "
            "three hydrogen ions and three hydrogencarbonate ions above an arrow, three molecules of carbon dioxide and three "
            "of water below it. What the symbols say: the curve of the mass, which falls from 148.90 to 148.61 grams in 90 "
            "seconds.")
def three_views(c):
    page(c, FULL, 2.3)
    for x, words in ((1.85, "what you see"), (6.4, "what the particles do"), (11.3, "what the symbols say")):
        c.text((x, 5.5), words, pos="center")
    cup(c, 1.85, 0.75, 1.75, "148.75 g", 15, 0.6, seed=7)
    # the particles: three turns of H+ + HCO3- -> CO2 + H2O
    pt.conserved(BEFORE, AFTER)
    c.rounded_rect(4.05, 0.72, 8.75, 4.95, 0.15, color="muted", width=0.6)
    for i in range(3):
        x = 4.95 + 1.45 * i
        h = (x - 0.45, 3.65 + 0.4 * (i % 2))
        c.circle(h, 0.24, n=36, width=0.5, fill="white")
        c.label(h, r"\mathrm{H^+}", pos="center", tick=True)
        pt.molecule(c, (x + 0.2, 4.1 - 0.3 * (i % 2)), "HCO3-", r=R, turn=(20, -30, 60)[i], shapes=HCO3)
        c.arrow((x, 3.15), (x, 2.55), color="muted")
        pt.molecule(c, (x, 2.1 - 0.12 * (i % 2)), "CO2", r=R, turn=(15, -20, 40)[i])
        pt.molecule(c, (x + 0.05, 1.25), "H2O", r=R, turn=(0, 40, -30)[i])
    c.label((6.4, 0.33), r"\mathrm{H^+ + HCO_3^- \longrightarrow CO_2 + H_2O}", pos="center")
    f = frame(c, (0, 90), (148.5, 149.0), (10.0, 1.0, 12.3, 4.4))
    f.axes("t", "m", "s", "g", xticks=(0, 30, 60, 90), yticks=(148.6, 148.8, 149.0), yticklabels=["148.6", "148.8", "149.0"], over=0.3)
    f.curve(([t for t in range(91)], [MASS1[t] for t in range(91)]), color=FORMED)
