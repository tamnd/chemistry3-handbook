"""T3, Chapter 8, fig:dgr-jar-with-air. The jar of the test: water, a little of the substance, sludge with microbes, air, a meter."""

from _t3 import GONE, GREY, MARK, WATER, arrow, page, tint, words
from _t3_08 import MUD, jar, math, random, water

from chb.figlib import FULL, figure


@figure("t3-08-jar-with-air", size=(FULL, 3.4), kind="apparatus",
        alt="A closed jar with water up to the middle and air above it. In the water are a few molecules with tails and small round "
            "microbes. An arrow for oxygen goes from the air into the water, an arrow for carbon dioxide goes up. A pipe leads to a "
            "meter that counts what is breathed.")
def views(c):
    page(c, FULL, 3.4)
    jar(c, 4.6, 0.9, 4.6, 6.4, 0.55, lid=True)
    rnd = random.Random(6)
    spots = [(3.0, 3.9), (3.9, 1.6), (5.2, 3.6), (6.1, 2.2), (4.6, 2.6)]
    for x, y in spots:
        c.path([(x - 0.35 + 0.12 * i, y + (0.05 if i % 2 else -0.05)) for i in range(7)], color="ink", width=1.4)
        c.circle((x - 0.42, y), 0.09, fill="ink", color=None, layer=MARK)
    for x, y in ((3.1, 2.2), (3.3, 3.1), (4.3, 3.7), (5.4, 1.5), (5.3, 2.9), (6.3, 3.4), (2.75, 1.4)):
        c.circle((x, y), 0.15, fill=tint(MUD, 0.35), color=MUD, width=0.9, layer=MARK)
    arrow(c, [(3.4, 6.2), (3.4, 4.1)], colour=WATER, width=2)
    words(c, 3.15, 6.55, "O$_2$", colour=WATER)
    arrow(c, [(5.6, 4.0), (5.6, 6.1)], colour=GONE, width=2)
    words(c, 5.6, 6.5, "CO$_2$", colour=GONE)
    c.path([(4.6, 7.52), (4.6, 8.05), (9.9, 8.05), (9.9, 7.35)], color=GREY, width=1.6)
    c.circle((9.9, 6.55), 0.8, fill="white", color=GREY, width=1.6)
    for k in range(7):
        a = math.radians(210 - 40 * k)
        c.segment((9.9 + 0.62 * math.cos(a), 6.55 + 0.62 * math.sin(a)), (9.9 + 0.76 * math.cos(a), 6.55 + 0.76 * math.sin(a)), color=GREY, width=1)
    c.segment((9.9, 6.55), (10.3, 6.95), color="ink", width=1.8)
    words(c, 10.95, 6.75, ["a meter for", "the breath"], pos="right")
    for y, q, t in ((5.0, (6.4, 5.4), "air"), (4.0, (5.55, 3.6), "a little of the substance"), (3.0, (5.45, 2.9), "microbes from a sewage works"), (2.0, (6.5, 1.5), "water with salts, no other food")):
        c.segment((7.65, y), q, color=GREY, width=0.8, layer=MARK)
        words(c, 7.75, y, t, pos="right")
    words(c, 7.75, 1.15, "28 days, in the dark, near 20 °C", pos="right", colour="mutedtext")
