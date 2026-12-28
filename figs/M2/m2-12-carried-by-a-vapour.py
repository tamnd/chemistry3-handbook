"""Iron oxide is taken up by hydrogen chloride at a hot place and put down at a cooler place."""

from _m2_making import *


@figure("m2-12-carried-by-a-vapour", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A crack in a rock with a hot place on the left and a cooler place on the right. On the left lie crooked grains of iron oxide, on the right stand clear flat crystals of it. An upper arrow goes to the right with Fe2Cl6 and three H2O. A lower arrow goes back to the left with six HCl.")
def vapour(c):
    page(c, FULL, 2.3)
    c.polygon([(0.3, 0.6), (13.1, 0.6), (13.1, 5.3), (0.3, 5.3)], fill=tint(GREY, 0.72), color=tint(GREY, 0.72), width=0.4)
    c.polygon([(1.0, 1.5), (4.0, 1.15), (8.0, 1.3), (12.4, 1.2), (12.8, 3.1), (12.1, 4.7), (8.2, 4.45), (4.4, 4.75), (1.2, 4.5), (0.7, 3.0)], fill="white", color=EDGE, width=1.2)
    for k, (x, y, r) in enumerate(((1.6, 1.85, 0.4), (2.3, 1.8, 0.45), (3.05, 1.65, 0.36), (1.95, 2.45, 0.34), (2.7, 2.35, 0.32))):
        grain(c, x, y, r, "#7F1D1D", seed=k + 2, n=6, fill=0.5)
    for x, h, lean in ((10.3, 1.0, -0.25), (10.95, 1.45, 0.05), (11.6, 1.1, 0.3)):
        c.polygon([(x - 0.2, 1.25), (x + 0.2, 1.25), (x + 0.24 + lean, 1.25 + h), (x + lean, 1.45 + h), (x - 0.24 + lean, 1.25 + h)], fill=tint("#7F1D1D", 0.35), color="#7F1D1D", width=1.1)
    c.arrow((3.3, 3.45), (9.9, 3.45), color=AMBER, width=2.0)
    c.arrow((9.9, 2.25), (3.6, 2.25), color=TEAL, width=2.0)
    c.text((6.6, 3.85), r"$\mathrm{Fe_2Cl_6 + 3\,H_2O}$", color=AMBER)
    c.text((6.7, 1.83), r"$\mathrm{6\,HCl}$", color=TEAL)
    c.text((2.2, 3.5), r"$\mathrm{Fe_2O_3}$")
    c.text((11.0, 3.5), r"$\mathrm{Fe_2O_3}$")
    words(c, 2.2, 0.28, "hot", colour=ROSE)
    words(c, 11.0, 0.28, "less hot", colour=BLUE)
