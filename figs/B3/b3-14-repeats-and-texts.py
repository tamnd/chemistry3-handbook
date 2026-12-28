"""B3, Chapter 14, fig:cpr-repeats. The plan of the repeats, and one invented repeat that can fold back on itself."""

from _b3 import EDGE, page, tint
from _b3_01 import words
from _b3_14 import BLOCK, INKS, REPEAT, blocks
from _b3_strand import duplex, end
from chb.figlib import FULL, figure

ARMS = (0, 1, 2, 3, 7, 8, 9, 10)


@figure("b3-14-repeats-and-texts", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Above, a line with grey blocks that are all equal and coloured pieces between them that are all different. Below at the left, the repeat CGAGTATCTCG with its other strand; the four letters at each end are dark. Below at the right, one strand of it folded back: its first four letters pair with its last four, and three letters make a loop.")
def repeats(c):
    page(c, FULL, 2.75)
    mid = blocks(c, 0.75, 5.9, INKS[:4], 1.2, 1.45)
    words(c, 1.35, 6.45, "repeat")
    words(c, mid[0], 6.45, "32 letters", colour=INKS[0])
    words(c, 1.35 + 2.65, 6.45, "repeat")
    words(c, mid[1], 6.45, "32 others", colour=INKS[1])
    words(c, mid[2], 6.45, "32 others", colour=INKS[2])
    words(c, mid[3], 6.45, "32 others", colour=INKS[3])
    c.segment((0.75, 5.62), (0.35, 4.75), color=EDGE, width=0.8, dash="dashed")
    c.segment((1.95, 5.62), (8.1, 4.75), color=EDGE, width=0.8, dash="dashed")
    for a in (0, 7):
        c.rounded_rect(0.62 + 0.62 * a, 1.55, 0.62 + 0.62 * (a + 4) + 0.02, 4.65, 0.1, fill=tint(BLOCK, 0.72), color=None)
    duplex(c, 0.95, 2.35, REPEAT, pitch=0.62)
    words(c, 4.05, 1.0, "both strands of one repeat", colour="mutedtext")
    # one strand, folded back
    y, x = 1.75, 10.75
    left, right = [], []
    for k in range(4):
        left.append((x, y + 0.55 * k))
        right.append((x + 1.55, y + 0.55 * k))
    loop = [(x + 0.05, y + 2.35), (x + 0.775, y + 2.85), (x + 1.5, y + 2.35)]
    way = [*left, *loop, *right[::-1]]
    c.path(way, color=EDGE, width=1.4)
    for k, (u, v) in enumerate(way):
        if k < 4:
            c.segment((u, v), (u + 1.55, v), color="#93A3B8", width=1.2, dash="dashed")
    for k, (u, v) in enumerate(way):
        c.circle((u, v), 0.23, fill=tint(BLOCK, 0.35) if k in ARMS else "white", color=EDGE, width=0.9)
        words(c, u, v, REPEAT[k])
    end(c, x - 0.05, y - 0.38, "5", "below")
    end(c, x + 1.6, y - 0.38, "3", "below")
    words(c, x + 0.775, 0.55, "one strand, folded back", colour="mutedtext")
