"""P3, Chapter 2, fig:acc-three-views. One push: what you see, what the molecules do, what the symbols say."""

from _p3 import GREY, HEAT, STRUT, WORK, page, tint
from _p3_02 import HOT, STEEL, cylinder, molecules

from chb.figlib import FULL, figure

W, H = FULL, 2.6


@figure("p3-02-three-views-push", size=(W, H), kind="three-views",
        alt="Three pictures of one push. You see a pump with a warm foot. The particles: molecules hit a wall that comes towards them, and they fly back faster. The symbols: delta U equals q plus w, q is zero, so delta U equals w and is "
            "greater than zero.")
def views(c):
    page(c, W, H)
    for x, head in ((2.0, "you see"), (6.73, "the molecules"), (11.4, "the symbols")):
        c.text((x, 6.15), STRUT + head)
        c.rounded_rect(x - 1.95, 0.3, x + 1.95, 5.8, 0.12, color="muted", width=0.7)
    top = cylinder(c, 1.55, 0.95, 0.9, 3.6, 0.9, fill=HOT, rod=2.1)
    c.segment((1.4, top + 2.1), (2.6, top + 2.1), color="ink", width=4.0)
    c.arrow((0.75, 5.2), (0.75, 4.1), color=WORK, width=1.8)
    c.segment((1.2, 0.9), (2.8, 0.9), color="ink", width=2.6)
    c.text((2.65, 1.4), STRUT + "warm", pos="right", gap=0, color=HOT)
    c.polygon([(5.1, 4.3), (8.36, 4.3), (8.36, 4.65), (5.1, 4.65)], fill=tint(STEEL, 0.4), color=STEEL, width=0.9)
    for k in range(3):
        c.arrow((5.7 + 1.03 * k, 5.4), (5.7 + 1.03 * k, 4.75), color=WORK, width=1.4)
    molecules(c, (5.0, 0.5, 8.45, 2.2), 9, seed=21, colour=GREY)
    for x in (5.7, 7.4):
        c.arrow((x, 2.6), (x + 0.4, 4.22), color=GREY, width=1.2)
        c.arrow((x + 0.4, 4.22), (x + 0.92, 2.1), color=HEAT, width=2.0)
    c.text((11.4, 4.6), r"$\Delta U = q + w$")
    c.text((11.4, 3.6), "$q = 0$", color=HEAT)
    c.text((11.4, 2.6), r"$\Delta U = w > 0$", color=WORK)
    c.text((11.4, 1.5), STRUT + "so $T$ goes up")
