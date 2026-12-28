"""T3, Chapter 1, fig:www-four-sentences. The card with its four lines."""

from _t3 import GREY, page, tint, words
from chb.figlib import WIDE, figure


@figure("t3-01-four-sentences", size=(WIDE, 2.45), kind="drawing",
        alt="A card with four lines. What was it good for? What was not asked? Who found out? Which rule came? A dotted line for "
            "writing follows each question. No line asks who was guilty.")
def views(c):
    page(c, WIDE, 2.45)
    c.rounded_rect(0.3, 0.3, 10.5, 5.9, 0.25, color="ink", width=1.4, fill=tint("#B8860B", 0.93))
    words(c, 5.4, 5.45, "A case in four sentences")
    c.segment((0.7, 5.1), (10.1, 5.1), color=GREY, width=0.8)
    for i, t in enumerate(("What was it good for?", "What was not asked?", "Who found out?", "Which rule came?")):
        y = 4.45 - 1.12 * i
        c.circle((0.95, y), 0.25, fill="#FFFFFF", color="ink", width=1.0)
        words(c, 0.95, y, str(i + 1))
        words(c, 1.35, y, t, pos="right")
        c.segment((5.3, y - 0.12), (10.1, y - 0.12), color=GREY, width=0.8, dash="dotted")
        c.segment((1.45, y - 0.6), (10.1, y - 0.6), color=GREY, width=0.8, dash="dotted")
