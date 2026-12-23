"""O1, Chapter 11, fig:cjg-middle-bond. Lengths of bonds between carbon atoms in ethane, buta-1,3-diene and ethene."""

from _o1_11 import FIRST, SECOND, page, words

from chb.figlib import FULL, figure

H = 1.75
# Experimental lengths in pm: NIST CCCBDB (nistgeometry2022)
LENGTHS = [("ethane", 153.6, 1, "mutedtext"), ("buta-1,3-diene, middle", 147.6, 1, SECOND), ("ethene", 133.9, -1, "mutedtext"),
           ("buta-1,3-diene, ends", 133.7, 1, FIRST)]


@figure("o1-11-middle-bond-shorter", size=(FULL, H), aspect="auto", kind="graph",
        alt="A scale of length from 130 to 156 picometres. Ethene stands at 133.9 and the end bonds of buta-1,3-diene at 133.7. Its middle "
            "bond stands at 147.6, and the bond of ethane at 153.6.")
def lengths(c):
    page(c, FULL, H)

    def at(v):
        return 0.6 + (v - 130) * 12.2 / 26
    y = 1.95
    c.segment((at(130), y), (at(156), y), color="ink", width=0.9)
    for v in range(130, 157, 5):
        c.segment((at(v), y - 0.09), (at(v), y + 0.09), color="ink", width=0.9)
        words(c, at(v), y - 0.36, str(v), "mutedtext")
    words(c, at(156), y - 0.85, "length of the bond in pm", "mutedtext", "left")
    for name, v, side, colour in LENGTHS:
        c.circle((at(v), y), 0.13, fill=colour, color=colour)
        if side == 1:
            c.segment((at(v), y + 0.15), (at(v), y + 1.05), color=colour, width=0.8)
            words(c, at(v), y + 1.72, name, colour)
            words(c, at(v), y + 1.28, f"{v}", colour)
        else:
            c.segment((at(v), y - 0.15), (at(v), y - 0.85), color=colour, width=0.8)
            words(c, at(v), y - 1.1, name, colour)
            words(c, at(v), y - 1.52, f"{v}", colour)
