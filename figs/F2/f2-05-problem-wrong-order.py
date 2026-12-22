"""F2, Chapter 5, fig:mak-problem-wrong-order. Six cards with the steps of a solution, in a wrong order."""

import math

from _f2_05 import DEEP, PALE, SALT, WATER, crumbs, dropper, falling, funnel, liquid, neck_only, on_its_head, outline_of, rod, scale, tilted, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

WORDS = ["turn it ten times", "rinse, and the rinse goes in", "weigh", "drops up to the ring", "dissolve", "pour along the rod"]


def card(c, x, y, h):
    """A card in the window that is h high, with its lower left corner at (x, y)."""
    c.view(x, x + 1.45 * h, y, y + h)
    c.rounded_rect(x + 0.02 * h, y + 0.02 * h, x + 1.43 * h, y + 0.98 * h, 0.06 * h, fill=tint(SALT, 0.9), color="muted", width=0.8)


@figure("f2-05-problem-wrong-order", size=(FULL, 3.5), panels=6, cols=3, share=False, kind="drawing",
        alt="Six cards. a: a closed flask that stands on its head, turn it ten times. b: a beaker with a little water that is poured along a rod into a funnel, rinse, and the rinse goes in. "
            "c: salt on a balance, weigh. d: a dropper over the neck of a flask, drops up to the ring. e: salt in a beaker of water with a rod, dissolve. "
            "f: a beaker with solution that is poured along a rod into a funnel, pour along the rod.")
def cards(*cs):
    for c, words in zip(cs, WORDS, strict=True):
        c.caption = words
    t, r, a, d, b, p = cs

    card(t, -10.6, -1.0, 16.4)
    on_its_head(t, (-1.2, 0.8))
    t.path([(3.4 + 1.6 * math.cos(math.radians(u)), 6.8 + 3.4 * math.sin(math.radians(u))) for u in range(-80, 81, 8)], arrow="->", width=1.1)

    for c, angle, fill in ((r, 84, PALE), (p, 62, DEEP)):
        card(c, -11.4, 8.6, 17.0)
        neck_only(c, (-1.8, 0), 11.2)
        funnel(c, (-1.8, 13.0), w=2.5, stem=1.8)
        c.segment((1.02, 19.9), (-0.45, 15.1), color=fill if fill == DEEP else tint(WATER, 0.7), width=2.4)
        tilted(c, (1.2, 20.1), angle, w=4.6, h=5.6, fill=fill)
        rod(c, (-0.3, 15.0), (1.9, 22.4), 0.15)

    card(a, -3.7, -0.75, 5.1)
    top = scale(a, 0, 0, "2.19 g", w=4.4, h=1.35)
    a.path([(-1.0, top + 0.45), (-0.72, top), (0.72, top), (1.0, top + 0.45)], width=1.0)
    crumbs(a, 0, top + 0.05, 1.15, 0.42)

    card(d, -6.4, 7.3, 8.9)
    neck_only(d, (0, 0), 7.6, level=outline_of(100)[1] - 0.35)
    dropper(d, (0, 11.4), length=4.4, fill=PALE)
    falling(d, (0, 10.4))

    card(b, -8.2, -1.0, 11.4)
    beaker = ch.glass.beaker(b, (0, 0), 100)
    liquid(b, beaker, 3.0, fill=PALE)
    crumbs(b, 0.2, 0.05, 2.2, 0.5)
    rod(b, (-0.9, 0.5), (2.5, 9.4), 0.15)
