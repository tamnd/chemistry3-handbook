"""F2, Chapter 2, fig:lbl-h-and-p. From a hazard statement to a precaution and to the thing in the room."""

from _f2_label import GLASS, LIQUID, SAY, STEEL, card, flame, left, tint

from chb.figlib import FULL, figure

COLOURS = "real"


def goggles(c, x, y):
    c.rounded_rect(x - 1.0, y - 0.42, x + 1.0, y + 0.42, 0.3, fill=tint(GLASS, 0.75), color=STEEL, width=1.8)
    c.path([(x - 0.16, y - 0.42), (x, y - 0.1), (x + 0.16, y - 0.42)], fill="white", color=STEEL, width=1.4)
    for s in (-1, 1):
        c.path([(x + s * 1.0, y + 0.16), (x + s * 1.35, y + 0.22), (x + s * 1.35, y - 0.12), (x + s * 1.0, y - 0.1)], color=STEEL, width=1.2)


def no_flame(c, x, y):
    flame(c, x, y - 0.5, 1.0)
    c.circle((x, y), 0.68, color="#C81E1E", width=2.4)
    c.segment((x - 0.48, y + 0.48), (x + 0.48, y - 0.48), color="#C81E1E", width=2.4)


def waste(c, x, y):
    c.rounded_rect(x - 0.42, y - 0.65, x + 0.42, y + 0.4, 0.08, fill="white", width=1.0)
    c.path([(x - 0.4, y - 0.6), (x + 0.4, y - 0.6), (x + 0.4, y - 0.05), (x - 0.4, y - 0.05)], closed=True, fill=tint(LIQUID, 0.6), color=None)
    c.rounded_rect(x - 0.2, y + 0.4, x + 0.2, y + 0.66, 0.03, fill=tint(STEEL, 0.4), width=0.8)
    c.text((x + 0.6, y - 0.1), "waste", pos="right", gap=0)


@figure("f2-02-h-and-p", size=(FULL, 2.55), kind="map",
        alt="Three rows. Highly flammable liquid and vapour, then: Keep away from heat, sparks and open flames, then a crossed out flame. Causes "
            "serious eye damage, then: Wear eye protection, then goggles. Very toxic to aquatic life with long lasting effects, then: Avoid "
            "release to the environment, then a bottle for waste.")
def h_and_p(c):
    c.view(0, 13.4, 0, 6.5)
    for x, w in ((2.2, "H: what it can do"), (7.2, "P: what you do"), (11.9, "in the room")):
        c.text((x, 6.2), w, size="normalsize", color="#1D4ED8", gap=0)
    rows = [("H225", ["Highly flammable", "liquid and vapour"], "P210", ["Keep away from heat, sparks,", "open flames"], no_flame),
            ("H318", ["Causes serious", "eye damage"], "P280", ["Wear eye protection"], goggles),
            ("H410", ["Very toxic to aquatic life", "with long lasting effects"], "P273", ["Avoid release to", "the environment"], waste)]
    assert all(" ".join(h).split()[0] == SAY[k].split()[0] for k, h, *_ in rows)
    for i, (k, h, q, p, thing) in enumerate(rows):
        y = 4.95 - 1.95 * i
        for x0, x1, code, lines in ((0.05, 4.35, k, h), (5.05, 9.6, q, p)):
            card(c, x0, y - 0.85, x1, y + 0.85)
            left(c, x0 + 0.2, y + 0.48, code, color="muted")
            left(c, x0 + 0.2, y + 0.02, lines, step=0.42)
        c.arrow((4.38, y), (5.02, y), width=1.2)
        c.arrow((9.63, y), (10.3, y), width=1.2)
        thing(c, 11.9, y)
