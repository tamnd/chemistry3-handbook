"""M1, Chapter 10: nitroxide cap."""

from _m1_10 import arrow, page, scheme, words

from chb.figlib import FULL, figure


H = 1.9


@figure("m1-10-nitroxide-cap", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Left: the last unit of polystyrene with O-N at its end, and N in a ring of six with four methyl groups. Two half arrows open the C-O bond. Right: the chain with one electron at the "
            "carbon atom and the nitroxide with one at the oxygen atom, and two half arrows that close the bond.")
def nitroxide(c):
    page(c, FULL, H)
    name = "polystyrene-end-and-tempo"
    d, _ = scheme(c, name, 1, 0.4, 2.75, bond=0.74, rest=(1,))
    x = d.box[2] + 0.25
    for s in (0.09, -0.09):
        arrow(c, (x if s > 0 else x + 0.9, 2.9 + s), (x + 0.9 if s > 0 else x, 2.9 + s), width=0.9)
    e, _ = scheme(c, name, 2, x + 1.35, 2.75, bond=0.74, rest=(1,), glow=(3, 50))
    words(c, (d.box[0] + d.box[2]) / 2, 0.4, "asleep")
    words(c, (e.box[0] + e.box[2]) / 2, 0.4, "awake, with the cap beside it")
