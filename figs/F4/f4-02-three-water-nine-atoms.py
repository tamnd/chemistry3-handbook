"""F4, Chapter 2, fig:sym-three-water. Three molecules of water, counted: 3 molecules, 6 atoms of hydrogen, 3 of oxygen."""

from _f4_signs import COUNT, MARK, STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

GOT = ch.total({"H2O": 3})[0]
assert GOT == {"H": 6, "O": 3}


@figure("f4-02-three-water-nine-atoms", size=(FULL, 1.6), aspect="auto", kind="particles",
        alt="A box with three molecules of water. Beside it 3 H2O, and the count: 3 times 2 is 6 atoms of hydrogen, 3 times 1 is 3 atoms "
            "of oxygen, 9 atoms in all.")
def three_water(c):
    page(c, FULL, 1.6)
    ch.box(c, 0.2, 0.25, 6.2, 3.8)
    for x, y, t in ((1.3, 2.7, 20), (3.35, 1.35, 200), (5.05, 2.65, -40)):
        ch.molecule(c, (x, y), "H2O", r=0.62, turn=t, show="symbol")
    c.label((9.8, 3.3), r"\textcolor[HTML]{0F6868}{3}\,\mathrm{H_{\textcolor[HTML]{B45309}{2}}O}", pos="center", size="LARGE", box=(2.2, 0.7))
    for k, (words, n, name) in enumerate(((r"3\times 2", GOT["H"], "hydrogen"), (r"3\times 1", GOT["O"], "oxygen"))):
        c.label((8.5, 2.2 - 0.62 * k), words + rf" = {n}", pos="left")
        c.text((8.75, 2.2 - 0.62 * k), STRUT + "atoms of " + name, pos="right", gap=0)
    c.text((9.8, 0.62), STRUT + f"{sum(GOT.values())} atoms in 3 molecules", color=MARK)


assert COUNT == "#B45309" and MARK == "#0F6868"
