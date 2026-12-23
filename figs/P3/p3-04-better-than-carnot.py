"""P3, Chapter 4, fig:one-better-than-carnot. A better engine would drive the best round backward and make a ship without fuel."""

from _p3_04 import BIG, GREY, HEAT, STOCK, WORK, bath, flow, machine, page, say, tint
from _p3_border import balance

from chb.figlib import FULL, figure

H = 2.8
balance([100, -50, -40, -10], 0)
balance([-100, 60, 40], 0)
assert 40 / 100 == 1 - 300 / 500


@figure("p3-04-better-than-carnot", size=(FULL, H), kind="drawing",
        alt="Left: between a bath of 500 kelvin and one of 300 kelvin the best round runs backward: 60 joules in from the cold bath, 40 joules of work in, 100 joules out to "
            "the hot bath. Beside it the new engine takes 100 joules, gives 50 to the cold bath, 40 joules of work to the round and 10 joules of work outside. Right: "
            "the pair takes 10 joules from the cold bath and turns them into work.")
def better(c):
    page(c, FULL, H)
    bath(c, 0.05, 8.2, 6.65, "hot bath, 500 K", True)
    bath(c, 0.05, 8.2, 0.4, "cold bath, 300 K", False)
    c.rounded_rect(0.3, 1.75, 7.0, 5.4, 0.18, color=STOCK, width=1.4, dash="dashed", fill=tint(GREY, 0.95))
    machine(c, 1.7, 3.55, 6.34, 0.71, qh=-100, qc=60, r=0.86, names=("", "", ""))
    machine(c, 5.05, 3.55, 6.34, 0.71, qh=100, qc=-50, w=-10, r=0.72, reach=2.35, names=("", "", ""))
    flow(c, (4.33, 3.55), (2.56, 3.55), 40, 100, WORK, 0.27)
    for x, y, words, colour, pos in ((2.15, 5.85, "100 J", HEAT, "right"), (1.95, 1.25, "60 J", HEAT, "right"), (4.75, 5.85, "100 J", HEAT, "left"),
                                     (4.85, 1.25, "50 J", HEAT, "left"), (3.45, 3.75, "40 J", WORK, "above"), (7.6, 3.75, "10 J", WORK, "above")):
        say(c, x, y, words, colour, pos)
    for x, a, b in ((1.7, "best round", "backward"), (5.05, "new", "engine")):
        say(c, x, 3.75, a, size="footnotesize" if x < 2 else "")
        say(c, x, 3.35, b, size="footnotesize" if x < 2 else "")
    say(c, 8.95, 3.55, "$=$", size="Large")
    x = 11.0
    bath(c, 9.6, BIG - 0.05, 6.65, "500 K", True)
    bath(c, 9.6, BIG - 0.05, 0.4, "300 K", False)
    c.rounded_rect(x - 0.9, 2.65, x + 0.9, 4.45, 0.18, color=STOCK, width=1.4, dash="dashed", fill=tint(GREY, 0.95))
    say(c, x, 3.55, "the pair")
    flow(c, (x, 0.71), (x, 2.95), 10, 100, HEAT, 0.27)
    say(c, x + 0.2, 1.6, "10 J", HEAT, "right")
    flow(c, (x + 0.65, 3.55), (BIG - 0.05, 3.55), 10, 100, WORK, 0.27)
    say(c, x + 1.7, 3.75, "10 J", WORK, "above")
    say(c, x, 5.5, "nothing here", "mutedtext")
