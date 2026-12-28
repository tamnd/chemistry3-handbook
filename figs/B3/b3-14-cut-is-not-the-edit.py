"""B3, Chapter 14, fig:cpr-cut-is-not-the-edit. Who does what: the guide finds, the protein cuts, the cell mends, and only then the text is the old one or another one."""

from _b3 import EDGE, GREY, PROTEIN, RNA, page
from _b3_01 import lines, panel, words
from _b3_14 import cas9, cut, field, ladder
from chb.figlib import FULL, figure, tint

ORANGE, BLUE = "#B45309", "#1E3A8A"


@figure("b3-14-cut-is-not-the-edit", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Four panels with arrows between them. The guide, a piece of RNA, says where. Cas9 has cut both strands, and the text is still the old one. Two enzymes of the cell hold the ends together. In the last panel stand two results: the old text, and a text with an orange field where letters have changed.")
def not_the_edit(c):
    page(c, FULL, 2.35)
    heads = (("The guide", "says where", RNA), ("Cas9", "cuts there", PROTEIN), ("The cell", "mends the cut", ORANGE), ("The text", "is the old one, or not", EDGE))
    wide, gap = 3.05, 0.37
    for k, (who, what, ink) in enumerate(heads):
        x0 = 0.08 + k * (wide + gap)
        panel(c, x0, 0.1, x0 + wide, 5.85, ink, 0.96)
        mid, y = x0 + wide / 2, 3.35
        words(c, mid, 5.45, who, colour=ink)
        words(c, mid, 5.02, what)
        if k == 0:
            ladder(c, x0 + 0.2, x0 + wide - 0.2, y)
            c.path([(mid - 0.9, y - 0.95), (mid + 0.6, y - 0.95)], color=RNA, width=2.4)
            for j in range(8):
                u = mid - 0.8 + 0.19 * j
                c.segment((u, y - 0.95), (u, y - 0.72), color=RNA, width=1.1)
            c.arrow((mid - 0.15, y - 0.68), (mid - 0.15, y - 0.3), color=GREY, width=1.1)
            lines(c, mid, 1.35, ["no letter", "has changed"], colour=GREY)
        elif k == 1:
            cas9(c, mid - 0.02, y, 0.6, apart=1.05)
            ladder(c, x0 + 0.2, mid - 0.12, y)
            ladder(c, mid + 0.12, x0 + wide - 0.2, y)
            cut(c, mid, y, 0.27)
            lines(c, mid, 1.35, ["no letter", "has changed"], colour=GREY)
        elif k == 2:
            ladder(c, x0 + 0.2, mid - 0.16, y)
            ladder(c, mid + 0.16, x0 + wide - 0.2, y)
            for s in (-1, 1):
                c.circle((mid + 0.42 * s, y), 0.43, fill=tint(ORANGE, 0.72), color=ORANGE, width=1.2)
            lines(c, mid, 1.35, ["here letters", "get lost or added"], colour=ORANGE)
        else:
            for v, new in ((3.95, False), (2.4, True)):
                ladder(c, x0 + 0.2, x0 + wide - 0.2, v)
                if new:
                    field(c, mid - 0.25, mid + 0.25, v, 0.62, "#FDE7C8", ORANGE)
                words(c, mid, v - 0.62, "another text" if new else "the old text", colour=ORANGE if new else GREY)
        if k:
            c.arrow((x0 - gap - 0.02, y), (x0 + 0.02, y), color=EDGE, width=1.6)
