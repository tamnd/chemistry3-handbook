"""P2, Chapter 11, fig:ele-cell-zoom. The two faces of the cell: an atom leaves the zinc, an ion joins the copper."""

from _p2_11 import BLUE, ELECTRON, electron

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import elements as el

R, STEP, X = 0.42, 0.86, 6.9


@figure("p2-11-cell-zoom", size=(FULL, 3.2), kind="particles",
        alt="Left, the face of the zinc strip: eleven zinc atoms, one empty place at the edge, and a zinc ion with two "
            "plus in the water beside it. Two electrons go up in the metal to the wire. Right, the face of the copper "
            "strip: two electrons come down from the wire, and a copper ion with two plus goes to a free place among "
            "eleven copper atoms.")
def zoom(c):
    for x0, x1, m0, m1, colour, k in ((-0.55, 4.6, -0.55, 2.2, "muted", 0.95), (X, X + 5.15, X + 2.4, X + 5.15, BLUE, 0.85)):
        c.path([(x0, -0.55), (x1, -0.55), (x1, 3.75), (x0, 3.75)], closed=True, color=None, fill=tint(colour, k), layer=BACK)
        c.path([(m0, -0.55), (m1, -0.55), (m1, 3.75), (m0, 3.75)], closed=True, color=None, fill=tint("muted", 0.8), layer=BACK)
    xc = X + 2.4 + 0.48
    places = [(i, j) for i in range(3) for j in range(4)]
    zinc = [p for p in places if p != (2, 1)]
    copper = [p for p in places if p != (0, 1)]
    assert len(zinc) == len(copper) == 11
    for i, j in zinc:
        el.atom(c, (i * STEP, j * STEP), "Zn", r=R)
    for i, j in copper:
        el.atom(c, (xc + i * STEP, j * STEP), "Cu", r=R)
    el.atom(c, (3.65, STEP), "Zn", r=R, charge=2)
    c.arrow((2 * STEP - 0.1, STEP), (3.15, STEP), color="muted", dash="dashed")
    el.atom(c, (X + 0.85, STEP), "Cu", r=R, charge=2)
    c.arrow((X + 1.37, STEP), (xc - 0.05, STEP), color="muted", dash="dashed")
    for x, up in ((0.43, 1), (1.29, 1), (xc + 0.43, 0), (xc + 1.29, 0)):
        electron(c, (x, 3.24), 0.14)
        c.arrow((x, 3.45 if up else 4.2), (x, 4.2 if up else 3.45), color=ELECTRON, width=1.0)
    c.arrow((2.2, 4.45), (xc - 0.6, 4.45), color=ELECTRON, width=1.0, dash="dashed")
    c.text((0.86, 4.45), "to the wire", color=ELECTRON)
    c.text((xc + 0.86, 4.45), "from the wire", color=ELECTRON)
    c.label((1.9, -0.98), "\\mathrm{Zn \\longrightarrow Zn^{2+} + 2\\,e^-}", pos="center")
    c.label((X + 2.6, -0.98), "\\mathrm{Cu^{2+} + 2\\,e^- \\longrightarrow Cu}", pos="center")
    c.text((3.4, 3.4), "water")
    c.text((X + 1.2, 3.4), "water")
