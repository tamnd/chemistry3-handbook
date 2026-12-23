"""P4, Chapter 4, fig:ste-light-tells. The idea of the lamp: the rate against the number of iodine atoms, in two stories."""

from _p4_04 import FORWARD, FULL, HIDDEN, mol, page, pl, tint

from chb.figlib import figure


@figure("p4-04-light-tells", size=(FULL, 2.3), kind="graph",
        alt="Left a vessel with H2 and I2 in the dark, one pair of free iodine atoms, and beside it the same vessel under a lamp with more free atoms. Right the rate against the number of atoms, in units of the dark: a flat line for the "
            "story with molecules, and a curve that rises to 9 at three times the atoms for the story with atoms.")
def lamp(c):
    page(c, FULL, 2.3)
    r = 0.17
    for x, atoms, words in ((0.1, 1, "dark"), (3.3, 3, "lamp on")):
        c.path([(x, 1.0), (x + 2.9, 1.0), (x + 2.9, 3.9), (x, 3.9)], closed=True, width=0.9, fill="white" if atoms > 1 else tint("ink", 0.88), layer=0)
        for u, v, a in ((0.5, 3.3, 20), (2.2, 1.5, 100), (1.45, 2.3, 60)):
            mol(c, x + u, v, "H2", r, a)
        for u, v, a in ((0.6, 1.5, 50), (2.3, 2.9, 120)):
            mol(c, x + u, v, "I2", r, a)
        for u, v in ((1.5, 3.4), (0.45, 2.4), (1.4, 1.4), (2.0, 2.25), (1.0, 2.8), (2.6, 2.1))[:2 * atoms]:
            c.circle((x + u, v), 0.24, n=36, color=HIDDEN, width=0.9)
            mol(c, x + u, v, "I", r)
        c.text((x + 1.45, 0.6), words, pos="center")
    for u in (4.0, 4.75, 5.5):
        c.arrow((u + 0.3, 5.0), (u, 4.1), color="#D97706", width=1.3)
    c.circle((5.05, 5.35), 0.28, n=36, color="#D97706", width=1.0, fill=tint("#D97706", 0.6))
    f = pl.Frame(c, (0, 3.2), (0, 10), box=(8.0, 1.0, 12.5, 5.2))
    f.axes(r"[\mathrm{I}]", "r", "dark = 1", "dark = 1", xticks=(0, 1, 2, 3), yticks=(0, 1, 4, 9), over=0.2)
    f.curve(lambda x: x * x, 1, 3.1, color=HIDDEN)
    f.curve(lambda x: 1, 1, 3.1, color=FORWARD)
    for x in (1, 2, 3):
        c.point(f(x, x * x), color=HIDDEN, hollow=x > 1, r=2)
    c.text(f(2.2, 6.6), "atoms", pos="left", gap=0, color=HIDDEN)
    c.text(f(2.45, 1), "molecules", pos="above", gap=4, color=FORWARD)
