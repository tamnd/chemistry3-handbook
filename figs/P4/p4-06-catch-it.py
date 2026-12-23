"""P4, Chapter 6, fig:nev-catch-it. The NO3 goes home, or an NO catches it."""

from _p4_06 import BACK, FORWARD, FULL, HIDDEN, card, mol, page, tint

from chb.figlib import figure

from chb.figlib import particles as pt

assert pt.conserved({"NO": 1, "NO3": 1}, {"NO2": 2})


@figure("p4-06-catch-it", size=(FULL, 2.6), kind="particles",
        alt="Two panels. In both an N2O5 opens to NO2 and NO3. Left, an arrow leads back from the NO3 to the N2O5. Right, an NO stands beside the NO3, and an "
            "arrow leads from the two to a pair of NO2.")
def catch(c):
    page(c, FULL, 2.6)
    for x, words in ((0.1, "no catcher"), (6.85, "with NO beside it")):
        card(c, x, 0.1, x + 6.5, 5.85)
        c.text((x + 3.25, 6.2), words, pos="center")
        mol(c, (x + 1.55, 4.75), "N2O5", 0.23)
        c.label((x + 1.55, 5.45), "\\mathrm{N_2O_5}", pos="center")
        c.arrow((x + 1.75, 4.1), (x + 1.75, 2.75), color=FORWARD, width=1.2)
        c.text((x + 1.85, 3.42), "opens", pos="right", gap=2, color=FORWARD)
        mol(c, (x + 1.0, 1.75), "NO2", 0.23)
        c.label((x + 1.0, 0.85), "\\mathrm{NO_2}", pos="center")
        card(c, x + 2.0, 0.45, x + 3.5, 2.6, color=HIDDEN, fill=tint(HIDDEN, 0.88))
        mol(c, (x + 2.75, 1.75), "NO3", 0.23)
        c.label((x + 2.75, 0.85), "\\mathrm{NO_3}", pos="center")
    c.path([(3.35, 2.68), (4.6, 3.5), (4.4, 4.7), (3.65, 4.85)], color=BACK, width=1.4, arrow="->", smooth=True)
    c.text((4.72, 3.9), "goes home", pos="right", gap=0, color=BACK)
    mol(c, (11.45, 1.75), "NO", 0.23)
    c.label((11.45, 0.85), "\\mathrm{NO}", pos="center")
    c.arrow((11.1, 2.65), (11.6, 3.75), color=BACK, width=1.4)
    mol(c, (11.0, 4.5), "NO2", 0.23)
    mol(c, (12.45, 4.5), "NO2", 0.23)
    c.label((11.72, 5.25), "2\\,\\mathrm{NO_2}", pos="center")
    c.text((11.65, 3.2), "caught", pos="right", gap=0, color=BACK)
