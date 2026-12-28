"""B3, Chapter 6, fig:trx-summary. The four stations of transcription: find, open, walk, stop. For the summary."""

from _b3 import page, tint
from _b3_01 import panel, words
from _b3_06 import MACHINE, RNA, SIGMA, lane, polymerase
from chb.figlib import FULL, figure


@figure("b3-06-summary-reading", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Four panels. Find: the machine with an orange part sits on two boxes of the closed helix. Open: the helix is open at the second box. Walk: the machine is further along with a bubble and a longer message. Stop: a message with a hairpin and a row of U floats free, and the helix is closed.")
def summary(c):
    page(c, FULL, 2.75)
    for k, (title, text) in enumerate((("find", "the machine stays where the boxes fit"), ("open", "13 pairs or so come apart"), ("walk", "letter by letter, from 5$^\\prime$ to 3$^\\prime$"), ("stop", "a hairpin pulls, a row of U gives way"))):
        x, y = 0.03 + 6.72 * (k % 2), 3.6 - 3.5 * (k // 2)
        panel(c, x, y, x + 6.6, y + 3.3)
        words(c, x + 0.25, y + 2.95, title, "right", MACHINE)
        words(c, x + 3.3, y + 0.35, text, colour="mutedtext")
        v = y + 1.4
        if k < 3:
            polymerase(c, x + (2.4 if k < 2 else 4.1), v + 0.05, 2.6, 1.45)
        for a, ink in ((1.6, SIGMA), (2.7, MACHINE)):
            c.rounded_rect(x + a - 0.25, v - 0.24, x + a + 0.25, v + 0.24, 0.04, fill=tint(ink, 0.6), color=None)
        if k == 1:
            lane(c, x + 0.4, x + 6.2, v, (x + 2.45, x + 3.6), half=0.13, wide=0.4, width=2.4)
        elif k == 2:
            lane(c, x + 0.4, x + 6.2, v, (x + 3.3, x + 5.1), (x + 3.7, x + 4.8), half=0.13, wide=0.4, width=2.4, tail=(-1.3, 0.95))
        else:
            lane(c, x + 0.4, x + 6.2, v, half=0.13, width=2.4)
        if k < 2:
            c.segment((x + 1.6, v + 0.45), (x + 2.7, v + 0.45), color=SIGMA, width=4)
            for a in (1.6, 2.7):
                c.circle((x + a, v + 0.45), 0.2, fill=tint(SIGMA, 0.55), color=SIGMA, width=1.0)
        if k == 3:
            u = v + 0.65
            c.path([(x + 2.3, u), (x + 3.5, u), (x + 3.5, u + 0.6), (x + 3.4, u + 0.8), (x + 3.62, u + 0.98), (x + 3.84, u + 0.8), (x + 3.74, u + 0.6), (x + 3.74, u), (x + 4.4, u)], color=RNA, width=2.4)
            for i in range(4):
                c.segment((x + 3.5, u + 0.08 + 0.15 * i), (x + 3.74, u + 0.08 + 0.15 * i), color=RNA, width=1.0)
            words(c, x + 4.5, u, "UUUU", "right", RNA, size="footnotesize")
