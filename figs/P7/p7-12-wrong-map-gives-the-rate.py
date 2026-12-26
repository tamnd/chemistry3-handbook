"""P7, Chapter 12, fig:pou-wrong-map-gives-the-rate. A distance on the map is no speed."""

from _p7 import STRUT, page
from _p7_06 import bar
from _p7_12 import OXIDIZED, middle, paper, pipes, say, tint

from chb.figlib import FULL, MARK, figure

BOXES = {"F8": (7.9, 8.5, -0.35, -0.02), "C8": (5.4, 6.0, -0.52, -0.47)}


@figure("p7-12-wrong-map-gives-the-rate", size=(FULL, 2.8), kind="graph",
        alt="Left, crossed out: a map of iron with the box of pipe C8 in the field of dissolved iron and that of F8 in the fields of the solids, and the words C8 fast, F8 slow. Right, with a "
            "tick: two bars of weighed iron, C8 4.8 grams and F8 125 grams.")
def wrong(c):
    page(c, FULL, 2.8)
    f = paper(c, (1.5, 1.2, 7.3, 5.6), y=(-0.8, 0.0), yt=(-0.8, -0.4, 0), x=(3, 11), xt=(3, 5, 7, 9, 11))
    middle(c, f, width=0.9)
    for name, (x0, x1, y0, y1) in BOXES.items():
        c.path([f(x0, y0), f(x1, y0), f(x1, y1), f(x0, y1)], closed=True, width=1.5, color="accent", layer=MARK)
        say(c, f(x1 if name == "F8" else (x0 + x1) / 2, -0.12 if name == "F8" else y1), "F8: slow?" if name == "F8" else "C8: fast?", pos="right" if name == "F8" else "above", gap=3)
    x0, k = 9.0, 3.0 / 125
    for y, name in ((4.5, "C8"), (2.9, "F8")):
        g = pipes()[name][2]
        bar(c, x0, y - 0.3, x0 + k * g, y + 0.3, OXIDIZED, tint(OXIDIZED, 0.35))
        c.text((x0 - 0.1, y), STRUT + name, pos="left", gap=2)
        c.text((x0 + k * g, y), STRUT + f"{g:g} g", pos="right", gap=3)
    c.segment((x0, 2.2), (x0, 5.2), width=1.0)
    c.text((11.0, 1.4), STRUT + "weighed after seven years")
    for x, ok in ((4.2, False), (11.0, True)):
        y = 6.65
        if ok:
            c.path([(x - 1.75, y), (x - 1.6, y - 0.18), (x - 1.3, y + 0.22)], width=1.8, color="#0F766E")
        else:
            c.segment((x - 1.75, y - 0.2), (x - 1.35, y + 0.2), width=1.8, color="#BE123C")
            c.segment((x - 1.75, y + 0.2), (x - 1.35, y - 0.2), width=1.8, color="#BE123C")
        c.text((x - 1.1, y), STRUT + ("ask the balance" if ok else "read it off the map"), pos="right", gap=0)
