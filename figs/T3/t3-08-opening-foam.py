"""T3, Chapter 8, fig:dgr-opening-foam. Foam below a weir, higher than a person, with a village behind it."""

from _t3 import GREY, MAIN, WATER, arrow, page, says, tint, words
from _t3_08 import FOAM, MUD, foam, math, random, water

from chb.figlib import FULL, figure


@figure("t3-08-opening-foam", size=(FULL, 3.4), kind="drawing",
        alt="A river falls over a weir. Below the weir a white heap of bubbles stands on the water, higher than the person on the "
            "bank. Flakes of foam blow to the right over the bank towards two houses.")
def views(c):
    page(c, FULL, 3.4)
    water(c, 0.3, 4.1, 0.9, 4.4)
    c.polygon([(4.1, 0.6), (4.75, 0.6), (4.45, 4.3), (4.1, 4.3)], fill=tint(GREY, 0.45), color=GREY, width=1.2, layer=MAIN)
    c.polygon([(0.3, 0.45), (10.1, 0.45), (10.1, 0.9), (0.3, 0.9)], fill=tint(MUD, 0.55), color=None)
    water(c, 4.75, 9.6, 0.9, 2.0, waves=False)
    c.polygon([(9.6, 0.45), (13.1, 0.45), (13.1, 2.7), (10.1, 2.7)], fill=tint(MUD, 0.6), color=MUD, width=0.8)
    foam(c, 4.75, 9.5, 2.0, lambda x: 4.6 * math.sin(math.pi * (x - 4.3) / 5.6) ** 0.8, seed=4, n=760, r=(0.12, 0.3))
    rnd = random.Random(8)
    for i in range(16):
        x = 9.3 + 0.21 * i
        y = 6.1 + 0.8 * math.sin(i * 0.9) - 0.03 * i
        for _ in range(3):
            c.circle((x + rnd.uniform(-0.15, 0.15), y + rnd.uniform(-0.12, 0.12)), rnd.uniform(0.06, 0.13), fill="white", color=FOAM, width=0.6)
    c.circle((10.6, 4.2), 0.17, fill="ink", color=None)
    c.path([(10.6, 4.03), (10.6, 3.3)], color="ink", width=3)
    c.path([(10.42, 2.7), (10.6, 3.35), (10.78, 2.7)], color="ink", width=2)
    c.path([(10.3, 3.5), (10.6, 3.85), (10.9, 3.5)], color="ink", width=1.8)
    for x, w, h in ((11.5, 0.75, 0.8), (12.35, 0.7, 1.0)):
        c.polygon([(x, 2.7), (x + w, 2.7), (x + w, 2.7 + h), (x, 2.7 + h)], fill="white", color=GREY, width=1)
        c.polygon([(x - 0.1, 2.7 + h), (x + w + 0.1, 2.7 + h), (x + w / 2, 3.2 + h)], fill=tint(MUD, 0.3), color=GREY, width=1)
    words(c, 2.2, 5.0, "from the town")
    words(c, 7.1, 7.4, "foam")
    arrow(c, [(1.3, 3.0), (3.1, 3.0)], colour=WATER, width=1.8)
    says(c, 13.1, 0.12, "our drawing, not a photo")
