"""F6, Chapter 8, fig:smo-spring. Couper and Kekulé on one line of days, January to September 1858."""

import datetime

from _f6_08 import FULL, GREY, INK, SLIP, SOURCE, arrow, canvas, card, figure, say, tint

MONTHS = ("Jan", "Feb", "Mar", "Apr", "May", "June", "July", "Aug")
X0, X1 = 1.75, 13.2
at = lambda month, day: X0 + (X1 - X0) * (datetime.date(1858, month, day) - datetime.date(1858, 1, 1)).days / 243


@figure("f6-08-spring-of-1858", size=(FULL, 2.1), aspect="auto", kind="graph",
        alt="A line of the months January to August 1858. Above it is the way of Couper's paper: a grey dashed bar for early in 1858, when he gives it to Wurtz, a bar while it lies on the desk, 14 June, when it is read to the Academy, and August, when the long version appears. "
            "Below it is the paper of Kekulé: ready on 19 May, and in print soon after.")
def line(c):
    canvas(c, FULL, 2.1)
    y = 2.35
    c.segment((X0, y), (X1, y), color=INK, width=1.2)
    for k, name in enumerate(MONTHS, 1):
        c.segment((at(k, 1), y - 0.1), (at(k, 1), y + 0.1), color=INK, width=0.9)
        say(c, at(k, 1) + 0.08, y - 0.3, name, pos="right", color=GREY)
    c.segment((X1, y - 0.1), (X1, y + 0.1), color=INK, width=0.9)
    say(c, 0.05, 3.55, "Couper", pos="right", color=SLIP)
    say(c, 0.05, 1.25, "Kekulé", pos="right", color=SOURCE)
    c.rounded_rect(at(1, 4), 3.35, at(3, 20), 3.75, 0.06, color=GREY, width=1.0, dash="dashed", fill="white")
    say(c, at(1, 4), 4.6, ["gives his paper to Wurtz,", "\u201cearly in 1858\u201d"], pos="right", color=GREY)
    c.rounded_rect(at(3, 20), 3.35, at(6, 14), 3.75, 0.06, color=SLIP, width=1.0, fill=tint(SLIP, 0.75))
    say(c, (at(3, 20) + at(6, 14)) / 2, 3.55, "lies on the desk")
    c.segment((at(6, 14), y), (at(6, 14), 4.0), color=SLIP, width=1.6)
    say(c, at(6, 14), 4.6, ["14 June: read to", "the Academy"], color=SLIP)
    c.rounded_rect(at(8, 1), 3.35, X1, 3.75, 0.06, color=SLIP, width=1.0, fill=tint(SLIP, 0.55))
    say(c, X1, 4.6, ["August: the long", "version in print"], pos="left", color=SLIP)
    c.segment((at(5, 19), y), (at(5, 19), 1.0), color=SOURCE, width=1.6)
    say(c, at(5, 19) - 0.15, 1.25, "19 May: his paper is ready", pos="left", color=SOURCE)
    arrow(c, (at(5, 19), 1.25), (at(6, 20), 1.25), SOURCE)
    say(c, at(6, 20) + 0.12, 1.25, "in print soon after", pos="right", color=SOURCE)
    say(c, 0.05, 0.3, "A dashed bar is a time that we do not know exactly.", pos="right", color=GREY)
