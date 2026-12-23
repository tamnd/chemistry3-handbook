"""A1, Chapter 3, fig:std-opening. A tablet, and the things that stand behind its number, back to an ammeter, a clock and a weight."""

from _a1_03 import SALT, STRUT, W, ammeter, bottle, clock, heap, page, paper, saucer, tablet, tint, weight

from chb.figlib import FULL, figure


@figure("a1-03-opening-who-told", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="A white tablet. An arrow goes to a bottle with the label sodium hydroxide 0.1006 mol/L. An arrow goes to a saucer with a white "
            "salt, then one to a paper with a number, and the last one to an ammeter, a clock and a weight.")
def told(c):
    page(c, FULL, 2.5)
    c.polygon([(0.05, 0.05), (W - 0.05, 0.05), (W - 0.05, 1.05), (0.05, 1.05)], fill="#EFE6D8", color=None)
    c.segment((0.05, 1.05), (W - 0.05, 1.05), color="#A08A66", width=1.4)
    tablet(c, 1.15, 1.42, 1.35)
    bottle(c, 4.0, 1.05, 2.1, 3.7, ("sodium", "hydroxide", "0.1006", "mol/L"), fill="#F6E3CC", full=0.85)
    heap(c, 7.1, saucer(c, 7.1, 1.05, 2.3), 1.5, 0.65, seed=4)
    paper(c, 9.15, 1.05, 1.75, 2.5)
    for k, w in enumerate((0.9, 1.35, 1.35, 1.1)):
        c.segment((9.35, 1.4 + 0.27 * k), (9.35 + w, 1.4 + 0.27 * k), color="#9CA3AF", width=0.9)
    c.polygon([(9.25, 2.55), (10.8, 2.55), (10.8, 3.05), (9.25, 3.05)], fill=tint(SALT, 0.85), color=None)
    c.text((10.02, 2.8), STRUT + r"99.9934 \%")
    ammeter(c, 12.35, 4.05, 0.5)
    clock(c, 12.35, 2.75, 0.5)
    weight(c, 12.35, 1.05, 0.95)
    for x, t in ((1.15, "the result"), (4.0, "the solution"), (7.1, "the salt"), (10.02, "its paper"), (12.35, "the units")):
        c.text((x, 0.55), STRUT + t)
    y = 5.35
    for a, b, za, zb in ((1.3, 3.85, 2.0, 5.15), (4.15, 6.95, 5.15, 2.15), (7.3, 9.9, 2.15, 3.75), (10.2, 11.75, 3.75, 4.3)):
        t = [k / 24 for k in range(25)]
        top = y if a < 7 else 4.9
        way = [((1 - s) ** 2 * a + 2 * s * (1 - s) * (a + b) / 2 + s * s * b, (1 - s) ** 2 * za + 2 * s * (1 - s) * (top + 0.6) + s * s * zb) for s in t]
        c.path(way[:-1], color=SALT, width=1.7)
        c.arrow(way[-3], way[-1], color=SALT, width=1.7)
    c.text((1.3, 5.75), STRUT + "who told you?", pos="right", color=SALT)
