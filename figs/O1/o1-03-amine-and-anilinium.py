"""O1, Chapter 3, fig:whe-amines. Aniline shares its pair with the ring, and the ion with one more proton does not."""

from _o1_03 import RIGHT, heads, molecules, page, paint, pka, put, words

from chb.figlib import FULL, figure

COLOURS = "real"
ANILINE = molecules.mechanism("mechanisms/aniline-four-drawings.yaml")
ION, SMALL = molecules.structure("structures/anilinium.yaml"), molecules.structure("structures/methylammonium.yaml")
assert round(pka("methylammonium ion") - pka("anilinium ion"), 1) == 6.1


@figure("o1-03-amine-and-anilinium", size=(FULL, 3.5), kind="structure",
        alt="Above, two drawings of aniline with a sign with two heads between them. In the second one nitrogen has a double bond to the ring and a plus, and the "
            "neighbouring ring atom has a pair and a minus. Below, the anilinium ion with three hydrogens on nitrogen and 4.60, and the methylammonium ion with 10.66.")
def amines(c):
    page(c, FULL, 3.5)
    y = 6.45
    x = 2.0
    for k in (1, 2):
        trial = molecules.state(c.__class__(), ANILINE, k, (0, 0), bond=0.85)
        d = molecules.state(c, ANILINE, k, (x - trial.box[0], y - (trial.box[1] + trial.box[3]) / 2), bond=0.85, arrows=k == 1)
        if k == 1:
            x = heads(c, d.box[2] + 0.7, y - 0.3, 0.8) + 0.7
        else:
            paint(c, d, {ANILINE.states[1].index[2] + 1: -0.35}, signs=False)
    words(c, d.box[2] + 0.35, y + 0.2, "a share in", "ink", "right")
    words(c, d.box[2] + 0.35, y - 0.3, "the ring", "ink", "right")
    c.segment((0.3, 4.3), (12.9, 4.3), color="light", width=0.8)
    a = put(c, lambda cc, p: molecules.skeletal(cc, ION, p, bond=0.85), 1.0, 2.2)
    words(c, a.box[2] + 0.4, 2.45, r"$\mathrm{p}K_\mathrm{a}=4.60$", RIGHT, "right")
    words(c, a.box[2] + 0.4, 1.9, "no pair left to share", "ink", "right")
    b = put(c, lambda cc, p: molecules.lewis(cc, SMALL, p), 7.0, 2.2)
    words(c, b.box[2] + 0.4, 2.45, r"$\mathrm{p}K_\mathrm{a}=10.66$", "ink", "right")
    words(c, b.box[2] + 0.4, 1.9, "nothing was lost", "ink", "right")
