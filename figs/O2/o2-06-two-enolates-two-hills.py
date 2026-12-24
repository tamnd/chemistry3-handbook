"""O2, Chapter 6, fig:alp-two-hills. The energy on the ways to the two enolates of one ketone, drawn by eye."""

from _o2 import CENTRE, page
from _o2_01 import say
from _o2_06 import KETO_INK, smooth

from chb.figlib import FULL, figure

H = 2.6


@figure("o2-06-two-enolates-two-hills", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="A curve of energy with the ketone in a valley in the middle. To the left a low hill leads to a valley that is a little below the ketone: the enolate from the open side, formed faster. "
            "To the right a higher hill leads to a deeper valley: the enolate from the methyl side, more stable.")
def hills(c):
    page(c, FULL, H)
    keto, low, high, left, right = 3.3, 4.75, 5.75, 2.45, 1.45
    c.path([(0.5, 0.75), (0.5, 6.2)], color="ink", width=0.9, arrow="->")
    say(c, 0.75, 6.2, "energy", "mutedtext", "right")
    c.path([(0.9, left), *smooth([(2.4, left), (4.4, low), (6.4, keto), (7.2, keto), (9.2, high), (11.0, right)]), (12.7, right)], color="ink", width=1.5)
    for x, y, top, colour in ((4.4, keto, low, CENTRE), (9.2, keto, high, KETO_INK)):
        c.segment((x, y), (6.8 if x < 6 else 6.8, y), color="light", width=0.8, dash="dashed")
        c.path([(x, y), (x, top - 0.08)], color=colour, width=1.2, arrow="<->")
    say(c, 4.4, low + 0.4, "low hill: faster", CENTRE)
    say(c, 9.2, high + 0.4, "high hill: slower", KETO_INK)
    say(c, 6.8, keto - 0.4, "ketone and base")
    say(c, 0.75, left - 0.45, "enolate, open side", CENTRE, "right")
    say(c, 11.6, right - 0.45, "enolate, methyl side", KETO_INK)
    c.path([(12.5, left), (12.5, right + 0.05)], color="muted", width=0.9, arrow="<->")
    c.segment((2.4, left), (12.7, left), color="light", width=0.8, dash="dashed")
    say(c, 12.35, (left + right) / 2, "lower", "mutedtext", "left")
