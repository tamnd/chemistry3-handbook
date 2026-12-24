"""I2, Chapter 2, fig:lig-ammonium. The pair of ammonia is free, the pair of ammonium holds a proton."""

from _i2_02 import RIGHT, WRONG, bond, cross, disc, hook, letter, metal, molecule, page, pair, panel, put

from chb.figlib import FULL, figure


@figure("i2-02-ammonium-has-no-hand", size=(FULL, 2.15), aspect="auto", kind="structure",
        alt="Left ammonia with a lone pair on its nitrogen, and a metal M beside it with a hook: it can hold. Right the ammonium ion with four "
            "hydrogen atoms and no lone pair, and a metal M with a cross: no hand is free. Between them an arrow in both directions with one proton.")
def ammonium_has_no_hand(c):
    page(c, FULL, 2.15)
    panel(c, 0.1, 0.15, 5.2, 5.3, "ammonia")
    panel(c, 8.25, 0.15, 13.35, 5.3, "ammonium")
    o = (1.95, 2.95)
    disc(c, o, "N", 0.22)
    letter(c, o, "N", "N", white=False)
    for p in ((o[0] - 0.92, o[1]), (o[0], o[1] + 0.92), (o[0], o[1] - 0.92)):
        bond(c, o, p, 0.24, 0.18, width=1.0)
        letter(c, p, "H")
    pair(c, o, 0, 0.36)
    metal(c, (3.75, 2.95), r=0.4)
    hook(c, 4.6, 2.95, 0.22)
    c.text((2.65, 0.75), r"\strut the pair is free to hold", gap=0, color=RIGHT)
    d = put(c, molecule("ammonium"), (10.1, 2.95), bond=0.92, lewis=True)
    metal(c, (12.0, 2.95), r=0.4)
    cross(c, 12.8, 2.95, 0.18)
    c.text((10.8, 0.75), r"\strut the proton has the pair", gap=0, color=WRONG)
    c.arrow((5.55, 3.1), (7.9, 3.1), width=1.3)
    c.arrow((7.9, 2.8), (5.55, 2.8), width=1.3)
    c.text((6.72, 3.55), r"\strut a proton comes", gap=0)
    c.text((6.72, 2.35), r"\strut a proton goes", gap=0)
