"""A2, Chapter 1, fig:clu-opening. The board of the chapter: nine cards and four slips of paper from the instruments."""

from _a2 import page
from _a2_01 import LINES_A, NINE, record
from _a2_evidence import board, card, clipping, suspect, thread

from chb.figlib import FULL, figure

H = 3.55


@figure("a2-01-opening-evidence-board", size=(FULL, H), aspect="auto", kind="story",
        alt="A cork board. Nine pinned cards with skeletal formulas, numbered 1 to 9, hang in two rows and at the side. Below them hang four slips of paper: a mass "
            "spectrum, an infrared spectrum, a carbon spectrum with two lines and a proton spectrum with one line. Four threads run from the slips to a card with a question mark.")
def opening(c):
    page(c, FULL, H)
    board(c, 0.05, 0.05, 13.41, 8.97)
    at = [(1.6 + 2.56 * k, 7.75) for k in range(5)] + [(1.6 + 2.56 * k, 5.65) for k in (0, 1, 3, 4)]
    for n, (x, y) in zip(NINE, at, strict=True):
        suspect(c, record(n), x, y, 2.3, 1.85, number=n, bond=0.55, pinned=True)
    card(c, 6.72, 5.65, 2.3, 1.85, strong=True, colour="#BE123C", pinned=False)
    c.text((6.72, 5.55), r"\Large ?", color="#BE123C")
    slips = (("mass", [(0.3, 0.35), (0.42, 1.0), (0.75, 0.6)], "58"), ("infrared", [(0.33, 0.15), (0.62, 0.95), (0.75, 0.5), (0.85, 0.6)], "1715"),
             ("carbon", [(1 - s / 220, h) for s, h in LINES_A], "two lines"), ("proton", [(0.78, 1.0)], "one line"))
    for k, (who, lines, foot) in enumerate(slips):
        x = 1.9 + 3.22 * k
        clipping(c, who, x, 1.6, 2.9, 2.4, lines, foot)
        thread(c, None, None, ends=((x, 2.72), (5.95 + 0.51 * k, 4.82)), sag=0.05)
