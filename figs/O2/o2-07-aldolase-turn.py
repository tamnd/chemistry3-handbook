"""O2, Chapter 7, fig:ald-aldolase-turn. The ketone on lysine 229 of aldolase, from the crystal 2QUU. The still twin of interactive/aldolase-turn."""

from _o2_03 import mole
from _o2_07 import FULL, GIVE, TAKE, figure, np, page, say, tint

from chb.figlib import BACK, models

COLOURS = "real"
H = 2.75
SCALE, AT = 0.92, (6.4, 3.05)
# The atoms of the ketone (0 to 8) and of the side chain of lysine 229 (9 to 14) in chain A of the entry, turned so that the chain lies along x.
# The places in the entry stand in data/O2/aldolase-2quu.
ATOMS = [("C", -1.292, 0.001, 0.523), ("C", -0.511, 1.301, 0.178), ("C", -1.261, 2.611, -0.081), ("O", -0.349, 3.676, -0.316), ("O", -2.611, 0.07, -0.117),
         ("P", -3.576, -1.247, -0.098), ("O", -4.99, -0.772, -0.193), ("O", -3.199, -2.108, -1.271), ("O", -3.335, -1.972, 1.207), ("N", 0.783, 1.312, 0.107),
         ("C", 1.61, 0.12, 0.332), ("C", 3.089, 0.391, 0.046), ("C", 3.923, -0.895, 0.008), ("C", 5.425, -0.611, -0.174), ("C", 6.294, -1.877, -0.151)]
TIES = [(0, 1, 1), (1, 2, 1), (2, 3, 1), (0, 4, 1), (4, 5, 1), (5, 6, 1), (5, 7, 1), (5, 8, 1), (1, 9, 2), (9, 10, 1), (10, 11, 1), (11, 12, 1), (12, 13, 1), (13, 14, 1)]


@figure("o2-07-aldolase-turn", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="A model without H atoms. Left the ketone with its phosphate group, right the long side chain of lysine 229. A short double bond with a coloured band behind it joins the carbon atom of the ketone to the nitrogen atom of the lysine. A ring marks the alpha carbon, which carries an OH group: its oxygen atom stands at the top.")
def pocket(c):
    page(c, FULL, H)
    p = [models._place(np.array(a[1:]), 0, 0, AT, SCALE)[0] for a in ATOMS]
    c.segment(tuple(p[1]), tuple(p[9]), color=tint(TAKE, 0.6), width=20, layer=BACK)
    m = mole.Molecule("", [mole.Atom(a[0]) for a in ATOMS], [mole.Bond(a, b, n) for a, b, n in TIES],
                      record={"space": {"source": "2QUU", "xyz": [list(a[1:]) for a in ATOMS]}})
    models.molecule(c, m, 0, 0, SCALE, at=AT)
    c.circle(tuple(p[2]), 0.42, color=GIVE, width=1.8)
    say(c, p[2][0] - 0.6, p[2][1], "alpha carbon", GIVE, "left")
    say(c, p[9][0] + 0.1, p[9][1] + 0.55, "C=N, 1.30 Å", TAKE, "right")
    say(c, p[5][0] - 0.1, p[5][1] + 1.0, "phosphate", pos="left")
    say(c, p[11][0] + 0.55, p[11][1] + 0.15, "lysine 229", pos="right")
