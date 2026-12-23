"""P4, Chapter 6, fig:nev-marked-atoms. The NO3 of a plain N2O5 closes with a marked NO2."""

from _p4_06 import FORWARD, FULL, HIDDEN, SHAPES, card, mol, page, tint

from chb.figlib import figure

from chb.figlib import particles as pt

assert pt.conserved({"N2O5": 1, "NO2": 1}, {"NO2": 2, "NO3": 1}) and pt.conserved({"NO3": 1, "NO2": 1}, {"N2O5": 1})


def nitrogen(p, species, r=0.24):
    """The place of the last nitrogen of a molecule that stands at p."""
    x, y = [(x, y) for s, x, y in pt._balls(species, SHAPES) if s == "N"][-1]
    return p[0] + 2 * r * x, p[1] + 2 * r * y


def heavy(c, p, side="below"):
    """The mark: a thick ring around the heavy nitrogen, with its mass."""
    c.circle(p, 0.33, n=48, color=HIDDEN, width=1.8)
    c.label((p[0], p[1] + (0.38 if side == "above" else -0.36)), "15", pos=side, gap=1, color=HIDDEN, tick=True)


@figure("p4-06-marked-atoms", size=(FULL, 2.1), kind="particles",
        alt="Three panels from left to right. One: a plain N2O5 and an NO2 whose nitrogen has a ring and the number 15. Two: the N2O5 has opened to a plain NO2 "
            "and an NO3, and the marked NO2 comes near the NO3. Three: the plain NO2 is alone, and the new N2O5 has one nitrogen with the ring.")
def marked(c):
    page(c, FULL, 2.1)
    for i, words in enumerate(("before", "it opens", "it closes with the other")):
        x = 0.1 + 4.6 * i
        card(c, x, 0.75, x + 3.95, 5.0)
        c.text((x + 1.97, 0.35), words, pos="center")
        if i:
            c.arrow((x - 0.6, 2.9), (x - 0.05, 2.9), color=FORWARD, width=1.3)
    r = 0.24
    mol(c, (2.05, 3.8), "N2O5", r)
    mol(c, (2.05, 1.7), "NO2", r)
    heavy(c, nitrogen((2.05, 1.7), "NO2"))
    mol(c, (5.75, 3.95), "NO2", r)
    mol(c, (7.4, 3.6), "NO3", r)
    mol(c, (6.7, 1.7), "NO2", r)
    heavy(c, nitrogen((6.7, 1.7), "NO2"))
    mol(c, (10.2, 4.1), "NO2", r)
    mol(c, (11.25, 2.2), "N2O5", r)
    heavy(c, nitrogen((11.25, 2.2), "N2O5"), "above")
