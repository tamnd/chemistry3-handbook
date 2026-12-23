"""P4, Chapter 10, fig:whl-summary. A chain on one page: start, turn, brake, end and branch round the carriers."""

from _p4_10 import BACK, FORMED, FORWARD, FULL, GREY, HIDDEN, USED, page, pill, ring, way

from chb.figlib import figure


@figure("p4-10-summary-chain-kinetics", size=(FULL, 3.1), kind="mechanism",
        alt="In the middle a ring with the words the turn. On its left the start brings carriers. On its right the end takes them away in pairs. "
            "From the upper left the partners go in, and to the upper right the product comes out. Under the ring there are two boxes: the brake "
            "turns back, and a branch makes two carriers of one.")
def whole(c):
    page(c, FULL, 3.1)
    p, r = (6.73, 4.6), 1.55
    ring(c, p, r, 165, 20)
    ring(c, p, r, -15, -160)
    c.text((p[0], p[1] + 0.25), "the turn", pos="center", color=FORWARD)
    c.text((p[0], p[1] - 0.3), "carriers go round", pos="center", color=HIDDEN)
    pill(c, 1.5, p[1], "start", HIDDEN, 0.95, 0.4)
    way(c, (2.55, p[1]), (5.0, p[1]), color=HIDDEN, width=1.6)
    c.text((3.7, p[1]), "carriers come", pos="above", gap=4, color=HIDDEN)
    pill(c, 11.95, p[1], "end", GREY, 0.95, 0.4)
    way(c, (8.45, p[1]), (10.9, p[1]), color=GREY, width=1.6)
    c.text((9.7, p[1]), "carriers go", pos="above", gap=4, color=GREY)
    way(c, (4.0, 6.95), (5.75, 6.05), color=USED, width=1.4)
    c.text((3.85, 7.0), "partners", pos="left", gap=0, color=USED)
    way(c, (7.7, 6.05), (9.45, 6.95), color=FORMED, width=1.4)
    c.text((9.6, 7.0), "product", pos="right", gap=0, color=FORMED)
    way(c, (5.55, 3.35), (4.1, 1.95), color=BACK, width=1.4)
    pill(c, 3.2, 1.5, "brake: a step back", BACK, 2.0, 0.4)
    way(c, (7.9, 3.35), (9.35, 1.95), color=BACK, width=1.4)
    pill(c, 10.2, 1.5, "branch: one gives two", BACK, 2.3, 0.4)
    c.text((3.2, 0.65), "the product divides the rate", pos="center", color="muted")
    c.text((10.2, 0.65), "no level is left if branches win", pos="center", color="muted")
