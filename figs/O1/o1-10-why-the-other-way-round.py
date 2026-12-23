"""O1, Chapter 10, fig:alk-other-way. Hydrogen bromide and borane over the same alkene, with the poor and the rich end of each."""

from _o1_10 import GREY, POOR, RICH, letters, page, ring, words

from chb.figlib import FULL, figure

H = 2.55
EN = {"H": 2.20, "B": 2.04, "Br": 2.96}


@figure("o1-10-why-the-other-way-round", size=(FULL, H), kind="drawing",
        alt="Two pictures of 2-methylpropene with a partner above it. Left, hydrogen bromide: hydrogen, the poor end, stands over the end carbon atom, and bromine, the rich end, over the "
            "branched one. Right, borane: boron, the poor end, stands over the end carbon atom, and hydrogen, the rich end, over the branched one.")
def other(c):
    page(c, FULL, H)
    for x, poor, rich, name in ((2.2, "H", "Br", "hydrogen bromide"), (9.0, "B", "H", "borane")):
        assert EN[poor] < EN[rich]
        a = {1: (0, 0, "C"), 2: (1.7, 0, r"$\mathrm{CH_2}$"), 3: (-0.75, -0.55, r"$\mathrm{H_3C}$"), 4: (-0.75, 0.55, r"$\mathrm{H_3C}$"),
             5: (0, 2.0, rich), 6: (1.7, 2.0, poor)}
        bonds = [(1, 2, 2), (1, 3), (1, 4), (5, 6)]
        if poor == "B":
            a |= {7: (2.35, 2.6, "H"), 8: (2.5, 1.7, "H")}
            bonds += [(6, 7), (6, 8)]
        at = letters(c, a, bonds, (x, 1.75), 1.15, trim=0.27)
        ring(c, at[6], 0.3, POOR)
        ring(c, at[5], 0.3, RICH)
        for k, colour, sign, el in ((6, POOR, "+", poor), (5, RICH, "-", rich)):
            words(c, at[k][0], at[k][1] + 0.95, f"$\\delta{sign}$", colour)
            words(c, at[k][0], at[k][1] + 0.55, f"{EN[el]:.2f}", colour)
            c.path([(at[k][0], at[k][1] - 0.4), (at[k][0], at[k - 4 if k == 6 else 1][1] + 0.35)], color=colour, width=0.8, dash="dashed", arrow="->")
        words(c, x + 1.0, 0.25, name, GREY)
    c.segment((6.7, 0.3), (6.7, 6.0), color="light", width=0.6)
