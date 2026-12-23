"""P4, Chapter 6, fig:nev-problem-nitrogen. Two NO pair up, part again or wait for an oxygen."""

from _p4_06 import FULL, HIDDEN, back_and_forth, card, mol, page, tint

from chb.figlib import figure

from chb.figlib import particles as pt

assert pt.conserved({"NO": 2, "O2": 1}, {"NO2": 2}) and pt.conserved({"NO": 2}, {"N2O2": 1})


@figure("p4-06-problem-nitrogen-and-oxygen", size=(FULL, 1.75), kind="mechanism",
        alt="From left to right: two molecules NO; a double arrow with k1 above and k minus 1 below; the pair N2O2 in a purple field; an arrow with k2 above and O2 coming in; two molecules "
            "NO2.")
def pair(c):
    page(c, FULL, 1.75)
    y = 2.3
    mol(c, (1.0, y + 0.55), "NO", 0.25)
    mol(c, (1.0, y - 0.45), "NO", 0.25)
    c.label((1.0, 0.75), "2\\,\\mathrm{NO}", pos="center")
    back_and_forth(c, 2.2, 4.0, y)
    c.label((3.1, y + 0.25), "k_1", pos="above", gap=2)
    c.label((3.1, y - 0.25), "k_{-1}", pos="below", gap=2)
    card(c, 4.55, 1.35, 7.45, 3.2, color=HIDDEN, fill=tint(HIDDEN, 0.88))
    mol(c, (6.0, y), "N2O2", 0.25)
    c.label((6.0, 0.75), "\\mathrm{N_2O_2}", pos="center", color=HIDDEN)
    c.arrow((7.9, y), (10.2, y))
    c.label((9.05, y - 0.15), "k_2", pos="below", gap=2)
    mol(c, (8.75, 3.75), "O2", 0.25)
    c.label((9.7, 3.75), "\\mathrm{O_2}", pos="center")
    c.arrow((8.75, 3.3), (8.95, y + 0.12), width=0.9)
    mol(c, (11.6, y + 0.6), "NO2", 0.25)
    mol(c, (11.6, y - 0.55), "NO2", 0.25)
    c.label((11.6, 0.75), "2\\,\\mathrm{NO_2}", pos="center")
