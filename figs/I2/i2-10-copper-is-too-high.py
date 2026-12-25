"""I2, Chapter 10, fig:stb-copper-high. Nickel(II) with six equal places and copper(II) with four near and two far ones. Ideal shapes: the far
bonds are drawn 1.4 times as long, which is no measured number."""
from _i2 import STRUT, page
from _i2_complex import SIX, ball, centre, hashed, octahedron, plain, wedge

from chb.figlib import FULL, figure

H = 2.9


@figure("i2-10-copper-is-too-high", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left: a nickel ion with six neighbours at equal distances. Right: a copper ion with four near neighbours in a plane, and one above and "
            "one below that stand further away, on dashed lines.")
def high(c):
    page(c, FULL, H)
    octahedron(c, 3.3, 3.75, "Ni", ["N"] * 6, s=1.75, r=0.36)
    x, y, r, m = 10.0, 3.75, 0.36, 0.3
    at = [(x + 1.6 * u * (1 if k > 1 else 1.0), y + 1.6 * v * (1 if k > 1 else 1.42)) for k, (u, v) in enumerate(SIX)]
    for k in (4, 5):
        hashed(c, (x, y), at[k], m, r)
        ball(c, at[k], "N", r)
    for k in (0, 1):
        c.segment((x, y + (m if k == 0 else -m)), (x, at[k][1] - (r if k == 0 else -r)), color="mutedtext", width=1.3, dash="dashed")
        ball(c, at[k], "O", r)
    centre(c, (x, y), "Cu", m)
    for k in (2, 3):
        wedge(c, (x, y), at[k], m, r)
        ball(c, at[k], "N", r)
    c.text((3.3, 0.4), STRUT + "six places, all alike", gap=0)
    c.text((10.0, 0.4), STRUT + "four near, two far", gap=0)
    c.text((10.55, at[0][1]), STRUT + "far", pos="right", gap=0, color="mutedtext")
    c.text((10.55, at[1][1]), STRUT + "far", pos="right", gap=0, color="mutedtext")
