"""F2, Chapter 11, fig:air-lift. A vessel of liquid nitrogen goes up in a lift, and nobody goes with it."""

from _f2_01 import CLOTH, person, words
from _f2_11 import NITROGEN, STEEL, tint

from chb.figlib import WIDE, figure


@figure("f2-11-dewar-and-lift", size=(WIDE, 2.75), kind="drawing",
        alt="A house with two floors in section. In the shaft of the lift hangs a cabin between the floors, and in it stands a vessel of liquid nitrogen with nobody beside it. "
            "On the lower floor one person stands at the button and sends the lift. On the upper floor another person waits.")
def lift(c):
    c.view(0, 10.7, 0, 6.92)
    lo, up = 0.3, 3.65
    a, b = 4.2, 6.5                              # the shaft
    c.polygon([(a, lo), (b, lo), (b, 6.8), (a, 6.8)], fill=tint(STEEL, 0.85), color=None)
    c.segment((0.2, lo), (10.5, lo), color="ink", width=1.6)
    for x0, x1 in ((0.2, a), (b, 10.5)):
        c.polygon([(x0, up - 0.16), (x1, up - 0.16), (x1, up), (x0, up)], fill=tint(STEEL, 0.35), color="ink", width=0.8)
    for x in (a, b):
        c.segment((x, lo), (x, 6.8), color="ink", width=1.2)
    # the cabin and its rope, between the two floors
    c.segment((5.35, 6.8), (5.35, 4.85), color="ink", width=1.4)
    c.polygon([(4.4, 2.1), (6.3, 2.1), (6.3, 4.85), (4.4, 4.85)], fill="white", color="ink", width=1.4)
    c.rounded_rect(4.95, 2.25, 5.75, 3.5, 0.18, fill=tint(NITROGEN, 0.55), color="ink", width=1.0)
    c.polygon([(5.2, 3.5), (5.5, 3.5), (5.5, 3.75), (5.2, 3.75)], fill=tint(STEEL, 0.4), color="ink", width=0.9)
    c.text((5.35, 2.85), "N$_2$", gap=0)
    for x in (5.1, 5.6):
        c.circle((x, 2.2), 0.09, fill="ink", color=None)
    c.segment((6.75, 1.5), (6.75, 2.9), color=NITROGEN, width=1.6, arrow="->")
    # the button and the two people
    c.rounded_rect(3.75, 1.65, 3.98, 2.1, 0.05, fill="white", color="ink", width=0.9)
    c.circle((3.865, 1.87), 0.07, fill="#C0392B", color=None)
    person(c, 2.75, lo, 2.75, CLOTH[0], arms=[[(0.1, 0.7), (0.24, 0.62), (0.385, 0.575)], [(-0.1, 0.7), (-0.17, 0.54), (-0.15, 0.4)]])
    person(c, 8.2, up, 2.75, CLOTH[2], arms=[[(0.1, 0.7), (0.17, 0.54), (0.15, 0.4)], [(-0.1, 0.7), (-0.17, 0.54), (-0.15, 0.4)]])
    words(c, 1.2, 1.9, ["sends", "the lift"])
    words(c, 9.75, 5.2, ["waits"])
    words(c, 8.45, 2.1, ["nobody rides", "with it"], color="#C0392B")
