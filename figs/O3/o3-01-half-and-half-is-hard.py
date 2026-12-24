"""O3, Chapter 1: half and half is hard."""

from _o3_01 import FILL, LEFT_OVER, axes, frame, lines, measured, page, tint, words

from chb.figlib import FULL, figure


@figure("o3-01-half-and-half-is-hard", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="The share of mixed products against the share of the pairs that part, a straight line from zero to 50 percent. A band "
            "at 30 percent plus or minus 2 goes over to the line and down to 0.60 plus or minus 0.04. Beside the graph stand two "
            "stories for this point. One: 60 of 100 pairs part, 40 stay together. Two: all pairs part, and 40 of 100 find the old "
            "partner.")
def half_and_half_is_hard(c):
    page(c, FULL, 2.75)
    at = axes(c, (1.35, 7.4, 1.15, 6.0), (0, 1), (0, 60), [0, 0.2, 0.4, 0.6, 0.8, 1], [0, 10, 20, 30, 40, 50], "share s of the pairs that part", "mixed products in percent")
    c.polygon([at(0, 28), at(0.56, 28), at(0.56, 0), at(0.64, 0), at(0.64, 32), at(0, 32)], fill=tint(LEFT_OVER, 0.8), color=None, layer=FILL)
    c.segment(at(0, 0), at(1, 50), color="ink", width=1.5)
    c.path([at(0, 30), at(0.6, 30), at(0.6, 0)], color=LEFT_OVER, width=0.9, dash="dashed")
    measured(c, *at(0.6, 30))
    for y, title, tell in ((5.1, "one story", ["60 of 100 pairs part,", "40 stay together"]), (2.35, "another story", ["all 100 pairs part,", "40 find the old partner"])):
        frame(c, 8.35, y - 1.1, 13.47, y + 1.1, k=0.97)
        words(c, 10.9, y + 0.65, title, "mutedtext")
        lines(c, 10.9, y - 0.25, tell)
