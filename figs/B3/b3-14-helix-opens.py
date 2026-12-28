"""B3, Chapter 14, fig:cpr-helix-opens. A strand changes its partner: nine of twenty letters are done. The moving figure is interactive/helix-opens."""

from _b3 import DNA, GREY, RNA, page, tint
from _b3_01 import words
from _b3_14 import TARGET, row
from _b3_strand import end, partner
from chb.figlib import FULL, figure

PITCH, DONE, LEFT, RIGHT = 0.46, 9, "GA", "CA"
ORANGE = "#B45309"
UPPER = LEFT + TARGET + "TGG" + RIGHT
LOWER = partner(UPPER)
GUIDE = TARGET.replace("T", "U")


@figure("b3-14-helix-opens", size=(FULL, 2.15), aspect="auto", kind="drawing",
        alt="Two strands of 27 letters lie side by side with their letters paired. At the right, two letters G are orange. In the nine places to their left the lower strand has moved down and is paired with a pink strand of RNA under it. The other eleven letters of the RNA hang free at the left. An arrow shows that the opening runs to the left.")
def helix_opens(c):
    page(c, FULL, 2.15)
    x, top, shut, low, rna, free = 0.65, 4.0, 3.35, 2.35, 1.7, 0.95
    n = len(UPPER)
    gg = {len(LEFT) + 21, len(LEFT) + 22}
    opened = set(range(len(LEFT) + 20 - DONE, len(LEFT) + 20))
    blue, pink = tint(DNA, 0.86), tint(RNA, 0.86)

    def at(k):
        return x + (k + 0.5) * PITCH
    for k in range(n):
        if k in opened:
            c.segment((at(k), low), (at(k), rna), color=tint(RNA, 0.3), width=1.6)
        else:
            c.segment((at(k), top), (at(k), shut), color=tint(DNA, 0.4), width=1.6)
    a, b = min(opened), max(opened)
    c.segment((at(a) - 0.2, low), (at(a - 1), shut), color=DNA, width=1.4)
    c.segment((at(b) + 0.2, low), (at(b + 1), shut), color=DNA, width=1.4)
    c.segment((at(a) - 0.2, rna), (at(a - 1), free), color=RNA, width=1.4)
    row(c, x, top, UPPER, PITCH, fills={k: ("#FDE7C8" if k in gg else blue) for k in range(n)}, line=DNA)
    row(c, x, shut, LOWER[:a], PITCH, fills=dict.fromkeys(range(n), blue), line=DNA)
    row(c, x + (b + 1) * PITCH, shut, LOWER[b + 1:], PITCH, fills=dict.fromkeys(range(n), blue), line=DNA)
    row(c, x + a * PITCH, low, LOWER[a:b + 1], PITCH, fills=dict.fromkeys(range(n), blue), line=DNA)
    row(c, x + a * PITCH, rna, GUIDE[a - 2:], PITCH, fills=dict.fromkeys(range(n), pink), line=RNA)
    row(c, x + 2 * PITCH, free, GUIDE[:a - 2], PITCH, fills=dict.fromkeys(range(n), pink), line=RNA)
    end(c, x, top, "5", "left")
    end(c, x, shut, "3", "left")
    end(c, x + 2 * PITCH, free, "5", "left")
    end(c, x + n * PITCH, top, "3", "right")
    end(c, x + n * PITCH, shut, "5", "right")
    words(c, at(len(LEFT) + 22) - PITCH / 2, 4.6, "begins here", colour=ORANGE)
    c.arrow((at(b), 4.6), (at(a), 4.6), color=ORANGE, width=1.5)
    words(c, at(a) - 0.25, 4.6, "the opening runs this way", "left", ORANGE)
    words(c, x + (b + 1.4) * PITCH, rna, "the RNA", "right", RNA)
    words(c, x + (b + 1.4) * PITCH, low, "changes its partner", "right", DNA)
    words(c, x + n * PITCH, 0.35, "9 of 20 letters are done", "left", GREY)
