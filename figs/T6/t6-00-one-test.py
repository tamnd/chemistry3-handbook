"""T6, Preface, fig:t6-one-test. Every vessel gets the same two chances, and each leaves another share."""

from _t6 import GREY, REAL, TANK, TUBE, mark, page, rect, says, tint, words
from _t6_00 import ONE_TEST

from chb.figlib import BACK, FULL, figure

H = 2.75
STEP = 0.46
INK = {"tank": TANK, "tube": TUBE, "real": REAL}


@figure("t6-00-one-test", size=(FULL, H), aspect="auto", kind="graph",
        alt="A table of eleven vessels, all with two chances and a first-order reaction, sorted by the share of A that has reacted. " + "; ".join(f"{say} {x:.3f}" for say, x, _, _ in ONE_TEST) + ". A square on a line from 0.6 to 0.9 marks each share.")
def views(c):
    page(c, FULL, H)
    x0, x1, top = 7.6, 12.4, 6.0

    def at(x):
        return x0 + (x1 - x0) * (x - 0.6) / 0.3

    words(c, 0.2, top + 0.55, "the vessel", pos="right", colour="mutedtext", gap=0)
    words(c, 5.95, top + 0.55, "chapter", colour="mutedtext")
    for v in (0.6, 0.7, 0.8, 0.9):
        words(c, at(v), top + 0.55, f"{v:.1f}", colour="mutedtext")
        c.segment((at(v), top + 0.28), (at(v), top - STEP * 10.5), color="light", width=0.7, layer=BACK)
    for k, (say, x, chapter, kind) in enumerate(ONE_TEST):
        y = top - STEP * k
        if k % 2 == 0:
            rect(c, 0.05, y - STEP / 2, 13.4, y + STEP / 2, colour=None, width=0, fill=tint(TANK, 0.95), layer=BACK)
        words(c, 0.2, y, say, pos="right", gap=0)
        words(c, 5.95, y, chapter)
        c.segment((x0 - 1.2, y), (at(x) - 0.2, y), color=GREY, width=0.6, dash="dotted")
        mark(c, at(x), y, colour=INK[kind], r=0.1)
        words(c, at(x) + 0.12, y, f"{x:.3f}", pos="right")
    says(c, 13.3, 0.6, "computed for a first-order reaction with two chances")
