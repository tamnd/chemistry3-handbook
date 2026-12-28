"""E3, Chapter 8. The border inside the steak and the measured depth of the red layer."""

from _e3_08 import BRIGHT, BROWN, COMPUTED, FULL, GREY, INK, PURPLE, WATER, dot, field, figure, graph, oxygen, page, table, words


@figure("e3-08-border-of-the-air", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Left, a cut through a steak with a bright red layer above, a thin brown line and a purple body, and molecules of "
             "oxygen that get fewer downwards. Right, the depth of the red layer in millimetres against the days for two packs. "
             "With 80 percent of oxygen it rises from 1.0 to 3.3 and falls to 2.3 on day 14. Under a film it rises to 2.1, "
             "falls to 1.8 and is gone on day 14.")
def border_of_the_air(c):
    page(c, FULL, 2.95)
    for y0, y1, color in ((1.2, 3.9, PURPLE), (3.9, 4.25, BROWN), (4.25, 5.35, BRIGHT)):
        field(c, 0.4, y0, 3.6, y1, fill=color, color=None)
    field(c, 0.4, 1.2, 3.6, 5.35, color=INK, width=0.9)
    for x, y, a in ((0.8, 5.85, 10), (1.5, 6.1, 70), (2.2, 5.8, -30), (2.9, 6.1, 20), (3.4, 5.75, 80), (0.9, 5.05, 40), (1.9, 5.1, -10), (2.9, 5.0, 60), (1.4, 4.6, 0), (2.5, 4.55, 30)):
        oxygen(c, x, y, 0.11, a)
    for y, name in ((5.8, "air"), (4.8, "red"), (4.07, "brown"), (2.6, "purple")):
        words(c, 3.8, y, name, pos="right")
    words(c, 2.0, 0.6, "a cut, seen from the side")
    f = graph(c, (0, 14.5), (0, 4), (6.5, 1.15, 13.1, 5.9), (0, 4, 7, 10, 14), (0, 1, 2, 3, 4), "days at 4 °C", "depth of the red layer / mm")
    rows = [r for r in table("red-layer", "depth") if r["animal"] == "young"]
    for pack, color in (("gas", BRIGHT), ("film", COMPUTED)):
        at = [(r["day"], r["depth_mm"]) for r in rows if r["pack"] == pack and r["depth_mm"] is not None]
        f.trace([p[0] for p in at], [p[1] for p in at], color, 1.4)
        for p in at:
            dot(c, f.P(p), "full", color)
    words(c, *f.P((8.2, 3.55)), "80 percent of oxygen", color=BRIGHT)
    words(c, *f.P((6.2, 1.45)), "film, with air", color=COMPUTED)
    words(c, *f.P((14, 0.45)), "none", pos="left", color=COMPUTED)
