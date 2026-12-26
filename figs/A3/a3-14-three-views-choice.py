"""A3, Chapter 14: three views choice."""

from _a3_14 import ANALYTE, DISTURB, INK, METAL, hook, page, strike, tea, tint, words
from chb.figlib import FULL, figure


@figure("a3-14-three-views-choice", size=(FULL, 2.35), aspect="auto", kind="three-views",
        alt="Three frames. (a) On the table: a cup of tea. (b) In the sample: a few full blue circles among many orange squares "
            "with a line. (c) On paper: a list of eight instruments, seven are crossed out and one has a hook.")
def three_views_choice(c):
    page(c, FULL, 2.35)
    for k, t in enumerate(("(a) on the table", "(b) in the sample", "(c) on paper")):
        x = 0.15 + 4.45 * k
        c.rounded_rect(x, 0.75, x + 4.2, 5.75, 0.15, color=METAL, width=0.8)
        words(c, x + 2.1, 0.38, t)
    c.segment((0.55, 1.6), (3.95, 1.6), color=INK, width=1.4)
    tea(c, 2.1, 1.62, 1.9)
    blue = ((5.6, 4.5), (7.5, 2.9), (6.1, 1.5))
    for p in blue:
        c.circle(p, 0.17, fill=ANALYTE, color=ANALYTE, width=0.6)
    for x, y in ((5.1, 5.1), (6.4, 5.2), (7.3, 4.8), (8.2, 5.2), (4.95, 3.9), (6.6, 4.1), (8.3, 4.2), (7.4, 3.8), (5.6, 3.3), (6.5, 3.1), (8.35, 3.2), (5.0, 2.5), (5.9, 2.4), (6.8, 2.1), (7.7, 1.9), (8.4, 2.3), (5.1, 1.4), (7.1, 1.25), (8.2, 1.3)):
        c.polygon([(x - 0.15, y - 0.15), (x + 0.15, y - 0.15), (x + 0.15, y + 0.15), (x - 0.15, y + 0.15)], fill=tint(DISTURB, 0.7), color=DISTURB, width=0.9)
        c.segment((x - 0.15, y - 0.15), (x + 0.15, y + 0.15), color=DISTURB, width=0.7)
    for k, (t, w) in enumerate((("scale", 1.2), ("coloured light", 2.5), ("flame", 1.2), ("infrared light", 2.4), ("gas column", 2.0), ("liquid column", 0), ("electrode", 1.7), ("two pans", 1.6))):
        y = 5.25 - 0.56 * k
        if w:
            strike(c, 11.35, y, t, w)
        else:
            words(c, 11.35, y, t)
            hook(c, 9.7, y, 0.17)
