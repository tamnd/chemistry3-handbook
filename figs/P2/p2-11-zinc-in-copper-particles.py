"""P2, Chapter 11, fig:ele-zinc-in-copper-particles. Two electrons cross at the face of the zinc: two moments."""

from _p2_11 import BLUE, ELECTRON, electron

from chb.figlib import BACK, FULL, MARK, figure, tint
from chb.figlib import chem as ch
from chb.figlib import elements as el

R = 0.42
STEP = 0.86


def metal(c, x, y, missing=()):
    """Three columns and four rows of zinc atoms, cut by the frame at the left."""
    for j in range(4):
        for i in range(3):
            if (i, j) not in missing:
                el.atom(c, (x + i * STEP, y + j * STEP), "Zn", r=R)


@figure("p2-11-zinc-in-copper-particles", size=(FULL, 2.55), kind="particles",
        alt="Two pictures of the face of a zinc strip. Before: twelve zinc atoms in the metal and two copper ions with "
            "the charge two plus in the water. One copper ion touches the metal. Two electrons in the metal go to it from a "
            "zinc atom. "
            "After: eleven zinc atoms and one copper atom on the metal, and one zinc ion with two plus and one copper "
            "ion in the water.")
def particles(c):
    ch.conserved({"Zn": 12, "Cu^2+": 2}, {"Zn": 11, "Zn^2+": 1, "Cu": 1, "Cu^2+": 1})
    for k, words in enumerate(("before", "after")):
        x = k * 7.0
        c.path([(x - 0.55, -0.55), (x + 5.6, -0.55), (x + 5.6, 3.15), (x - 0.55, 3.15)], closed=True, color=None,
               fill=tint(BLUE, 0.9), layer=BACK)
        c.path([(x - 0.55, -0.55), (x + 2.2, -0.55), (x + 2.2, 3.15), (x - 0.55, 3.15)], closed=True, color=None,
               fill=tint("muted", 0.8), layer=BACK)
        c.text((x + 0.8, 3.5), "zinc")
        c.text((x + 3.9, 3.5), "water with ions")
        c.text((x + 2.5, -0.95), words)
        el.atom(c, (x + 4.6, 0.25), "Cu", r=R, charge=2)
    metal(c, 0, 0)
    metal(c, 7.0, 0, missing=((2, 3),))
    el.atom(c, (2 * STEP + 2 * R, 1.29), "Cu", r=R, charge=2)
    # the two electrons stay in the metal all the way, from the atom that will leave to the copper ion at the face
    electron(c, (1.17, 2.15))
    electron(c, (1.42, 2.15))
    c.path([(1.6, 2.14), (1.95, 2.02), (2.12, 1.8), (2.28, 1.62)], color=ELECTRON, width=1.0, arrow="->", smooth=True, layer=MARK)
    c.label((2.25, 2.2), "2\\,\\mathrm{e}^-", pos="right", color=ELECTRON)
    c.arrow((5.85, 1.3), (6.25, 1.3), width=1.0)
    el.atom(c, (7.0 + 2 * STEP + 2 * R, 1.29), "Cu", r=R)
    el.atom(c, (7.0 + 4.0, 2.4), "Zn", r=R, charge=2)
    c.arrow((7.0 + 2 * STEP + 0.05, 3 * STEP - 0.05), (7.0 + 3.45, 2.45), color="muted", dash="dashed")
    ch.not_to_scale(c, (6.05, -0.95), water=False)
