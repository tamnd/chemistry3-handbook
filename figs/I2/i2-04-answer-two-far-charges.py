"""I2, Chapter 4, the answer to fig:cfs-two-charges: three levels, computed with the cloud of nickel(II)."""

from _i2_04 import AIMS, AXIAL, BETWEEN, GREY, d, energies, page, stair

from chb.figlib import FULL, figure


@figure("i2-04-answer-two-far-charges", size=(FULL, 2.3), aspect="auto", kind="energy-profile",
        alt="Three levels. At the top z squared alone at plus 1.8, then xz and yz together at plus 0.5, and at the bottom x squared minus y squared and xy together at minus 1.4, in gaps of "
            "the octahedron. A dashed line shows the mean.")
def answer_two_far_charges(c):
    page(c, FULL, 2.3)
    e = energies(AXIAL)
    y, k = 2.75, 1.3
    c.segment((2.6, y), (9.6, y), color="muted", width=0.8, dash="dashed")
    c.text((2.45, y), "mean", pos="left", gap=0, color="muted")
    for name, n, hue, words in (("z2", 1, AIMS, d("z2")), ("xz", 2, GREY, d("xz") + ", " + d("yz")), ("xy", 2, BETWEEN, d("x2-y2") + ", " + d("xy"))):
        stair(c, 5.5, y, k, [(e[name], n, hue, words + rf"\quad ${e[name]:+.1f}$")])
    assert abs(e["xy"] - e["x2-y2"]) < 1e-9 and abs(e["z2"] + 2 * e["xz"] + 2 * e["xy"]) < 1e-9
    c.text((0.3, 5.5), "energy, in gaps of the octahedron", pos="right", gap=0, color=GREY)
