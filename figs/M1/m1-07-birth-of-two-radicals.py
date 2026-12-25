"""M1, Chapter 7: birth of two radicals."""

from _m1_07 import GREY, page, scheme, way, words

from chb.figlib import FULL, figure


H = 1.75


@figure("m1-07-birth-of-two-radicals", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Left: AIBN, two carbon atoms with two methyl groups and one nitrile group each, joined by two nitrogen atoms with a double bond. Four half "
            "arrows start at the two bonds between carbon and nitrogen: one goes to each carbon atom, and two go between the nitrogen atoms. Right: a "
            "molecule of nitrogen between two radicals with one dot each, all three inside a dashed ring, the cage.")
def birth(c):
    page(c, FULL, H)
    d, _ = scheme(c, "aibn-breaks", 1, 0.35, 2.3, bond=0.86)
    x = way(c, d.box[2] + 0.25, 2.3, 0.8)
    e, at = scheme(c, "aibn-breaks", 2, x + 0.55, 2.3, bond=0.78, glow=(1, 8))
    x0, _, x1, _ = e.box
    c.rounded_rect(x0 - 0.22, 1.05, x1 + 0.22, 3.55, 0.5, color=GREY, width=1.0, dash="dashed")
    words(c, (d.box[0] + d.box[2]) / 2, 0.5, "AIBN")
    words(c, (x0 + x1) / 2, 4.0, "a cage of molecules round them", "mutedtext")
    words(c, at(1)[0], 0.5, "radical")
    words(c, at(8)[0], 0.5, "radical")
    words(c, (at(6)[0] + at(7)[0]) / 2, 0.5, "nitrogen")
