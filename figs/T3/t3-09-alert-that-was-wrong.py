"""T3, Chapter 9, fig:dlt-alert-that-was-wrong. An invented story: a molecule carries the shape that an alert flags, the card
cries "ask", yet the molecule is quiet. The alert was a false alarm. No real group, no real harm."""

from _t3 import GREY, WRONG, arrow, hook, page, says, words
from _t3_09 import ASK, bead
from chb.figlib import figure


@figure("t3-09-alert-that-was-wrong", size=(5.3, 2.3), kind="story",
        alt="Left: a molecule drawn as a dot that carries a small ring, the same ring an alert card flags, so the card cries ask. "
            "Right: the molecule after a real look, marked quiet with a tick. The alert fired, but the molecule did no harm: a false "
            "alarm. The story is invented, as the note says.")
def wrong(c):
    page(c, 5.3, 2.3)
    y = 3.3
    # the molecule carrying the flagged shape
    bead(c, 1.5, y, r=0.14, colour="ink")
    c.circle((2.0, y), 0.18, fill=None, color=ASK, width=1.4)
    c.segment((1.64, y), (1.82, y), color="ink", width=1.0)
    words(c, 1.8, y - 0.9, ["carries the", "flagged shape"], colour="ink", size="small")

    # the card cries ask
    c.rounded_rect(3.6, y - 0.75, 5.1, y + 0.9, 0.12, color=GREY, width=1.0, fill="#FFFFFF")
    c.circle((4.35, y + 0.22), 0.26, fill=None, color="ink", width=1.3)
    words(c, 4.35, y - 0.45, "ask", colour=ASK)

    arrow(c, [(5.5, y), (7.0, y)], kind="mass", colour=GREY)
    words(c, 6.25, y + 0.5, "a real look", colour="ink", size="small")

    # the verdict: quiet after all
    bead(c, 8.4, y, r=0.14, colour=GREY, ring=True)
    hook(c, 9.0, y, r=0.16)
    words(c, 8.7, y - 0.9, "quiet: it does not act", colour="ink", size="small")

    words(c, 13.46 / 2, 0.95, "the alert fired, the molecule did no harm: a false alarm", colour=WRONG, size="small")
    says(c, 13.2, 0.4, "invented to show that an alert is a question not a verdict")
