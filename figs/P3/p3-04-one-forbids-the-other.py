"""P3, Chapter 4, fig:one-one-forbids-the-other. A machine against Clausius and a usual engine make a machine against Kelvin."""

from _p3_04 import BIG, GREY, HEAT, STOCK, WORK, bath, flow, machine, page, say, tint
from _p3_border import balance

from chb.figlib import FULL, figure

H = 2.8
balance([100, -30, -70], 0)
balance([70, -70], 0)


@figure("p3-04-one-forbids-the-other", size=(FULL, H), kind="drawing",
        alt="Left: between a hot and a cold bath an engine takes 100 joules, does 30 joules of work and gives 70 joules to the cold bath. Beside it a forbidden "
            "machine carries 70 joules from the cold bath to the hot one. A dashed border goes around both. Right: seen from outside, the pair takes 30 joules "
            "from the hot bath and turns them into 30 joules of work.")
def pair(c):
    page(c, FULL, H)
    bath(c, 0.05, 7.9, 6.65, "hot bath", True)
    bath(c, 0.05, 7.9, 0.4, "cold bath", False)
    c.rounded_rect(0.3, 1.75, 6.75, 5.4, 0.18, color=STOCK, width=1.4, dash="dashed", fill=tint(GREY, 0.95))
    machine(c, 1.75, 3.55, 6.34, 0.71, qc=70, qh=-70, r=0.72, names=("", "", ""))
    machine(c, 4.6, 3.55, 6.34, 0.71, qh=100, qc=-70, w=-30, r=0.72, reach=2.45, names=("", "", ""))
    for x, y, words, colour, pos in ((1.95, 5.85, "70 J", HEAT, "right"), (1.95, 1.25, "70 J", HEAT, "right"), (4.35, 5.85, "100 J", HEAT, "left"),
                                     (4.35, 1.25, "70 J", HEAT, "left"), (7.25, 3.75, "30 J", WORK, "above")):
        say(c, x, y, words, colour, pos)
    say(c, 1.75, 3.75, "against")
    say(c, 1.75, 3.35, "Clausius")
    say(c, 4.6, 3.75, "usual")
    say(c, 4.6, 3.35, "engine")
    say(c, 8.75, 3.55, "$=$", size="Large")
    x = 10.9
    bath(c, 9.5, BIG - 0.05, 6.65, "hot bath", True)
    bath(c, 9.5, BIG - 0.05, 0.4, "cold bath", False)
    c.rounded_rect(x - 0.9, 2.65, x + 0.9, 4.45, 0.18, color=STOCK, width=1.4, dash="dashed", fill=tint(GREY, 0.95))
    say(c, x, 3.55, "the pair")
    flow(c, (x, 6.34), (x, 4.2), 30, 100, HEAT, 0.27)
    say(c, x - 0.2, 5.5, "30 J", HEAT, "left")
    flow(c, (x + 0.68, 3.55), (BIG - 0.05, 3.55), 30, 100, WORK, 0.27)
    say(c, x + 1.75, 3.75, "30 J", WORK, "above")
    say(c, x, 1.7, "nothing here", "mutedtext")
