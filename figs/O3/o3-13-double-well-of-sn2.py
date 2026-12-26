"""O3, Chapter 13: double well of sn2."""

from _o3_13 import GREY, INK, lines, page, profile, words
from chb.figlib import FULL, figure


@figure("o3-13-double-well-of-sn2", size=(FULL, 2.5), aspect="auto", kind="energy-profile",
        alt="A profile without numbers. From the level of chloride and iodomethane the curve falls into a valley with the pair, "
            "rises to a pass that is lower than the start, falls into a deeper valley with iodide and chloromethane, and rises to "
            "the level of the free products, which is lower than the start.")
def double_well_of_sn2(c):
    page(c, FULL, 2.5)
    pts = [(0.7, 4.9), (1.9, 4.9), (4.4, 2.9), (6.5, 4.25), (9.0, 1.4), (11.6, 2.7), (12.9, 2.7)]
    c.segment((0.7, 4.9), (12.9, 4.9), color=GREY, width=0.6, dash="dotted")
    profile(c, pts)
    words(c, 0.7, 5.3, r"chloride and iodomethane", pos="right")
    lines(c, 4.4, 2.35, ["first valley:", "chloride holds on"])
    words(c, 6.5, 4.6, "pass")
    lines(c, 9.0, 0.85, ["second valley:", "iodide holds on"])
    lines(c, 12.0, 2.15, ["the products", "fly apart"])
    words(c, 12.9, 5.2, "height of the start", "mutedtext", pos="left")
    c.arrow((0.35, 0.6), (0.35, 5.6), color=INK, width=0.9)
    words(c, 0.2, 5.9, "energy", pos="right")
