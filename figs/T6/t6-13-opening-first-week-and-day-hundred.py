"""T6, Chapter 13, opening. One plant on two days."""

from _t6 import TUBE, mol, page, panel, rect, says, words
from _t6_13 import bed

from chb.figlib import BACK, FULL, figure

H = 2.95


@figure("t6-13-opening-first-week-and-day-hundred", size=(FULL, H), kind="drawing",
        alt="Two cards with the same tube full of grains and the same feed. In the first week the grains are deep green, and of 100 molecules at the exit 95 are ochre and 5 violet. On day 100 the grains are pale green, and 78 are ochre and 22 violet.")
def draw(c):
    page(c, FULL, H)
    for x0, title, a, done in ((0.1, "the first week", 1.0, 95), (6.83, "day 100", 0.5, 78)):
        panel(c, x0, 0.55, x0 + 6.5, 7.4, title)
        rect(c, x0 + 1.15, 5.15, x0 + 5.35, 6.35, colour=TUBE, width=2.0, fill="#ffffff", layer=BACK)
        bed(c, x0 + 1.2, 5.2, x0 + 5.3, 6.3, lambda s, a=a: a, r=0.16)
        c.arrow((x0 + 0.3, 5.75), (x0 + 1.05, 5.75), color="ink", width=1.6)
        c.arrow((x0 + 5.45, 5.75), (x0 + 6.2, 5.75), color="ink", width=1.6)
        for i in range(100):
            mol(c, x0 + 2.15 + 0.32 * (i % 10), 4.35 - 0.32 * (i // 10), "A" if (i * 37) % 100 >= done else "B", 0.12)
        words(c, x0 + 1.2, 2.9, ["100", "at the", "exit"], colour="mutedtext")
        words(c, x0 + 3.25, 0.92, rf"{done} of 100 have reacted")
    says(c, 13.35, 0.2, "invented, drawn as a model")
