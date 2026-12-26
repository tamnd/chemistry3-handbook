"""O3, Chapter 6: valleys and passes."""

from _o3_06 import CENTRE, PASS, ground, lines, marble, page, road, words

from chb.figlib import FULL, figure


@figure("o3-06-valleys-and-passes", size=(FULL, 2.45), aspect="auto", kind="energy-profile",
        alt="An energy road with three valleys and two passes. A marble rests in each valley: the start, an intermediate in a shallow valley, and the product. On each of the two passes stands a marble with two arrows, "
            "one down to each side.")
def valleys_and_passes(c):
    page(c, FULL, 2.45)
    stops = [(1.4, 2.0), (4.2, 4.6), (6.6, 3.3), (8.8, 4.2), (11.9, 1.4)]
    ground(c, road(c, stops, ends=0.8), 0.45)
    for k, name in ((0, "start"), (2, "intermediate"), (4, "product")):
        x, y = stops[k]
        marble(c, x, y + 0.03, CENTRE)
        words(c, x, y - 0.4, name)
    lines(c, 6.6, 2.35, ["a shallow valley:", "you can catch it"], CENTRE)
    for k in (1, 3):
        x, y = stops[k]
        marble(c, x, y + 0.03)
        for s in (-1, 1):
            c.arrow((x + 0.22 * s, y + 0.2), (x + 0.85 * s, y - 0.1), color=PASS, width=1.0)
    words(c, 4.2, 5.4, "a pass", PASS)
    words(c, 8.8, 5.0, "a pass", PASS)
    words(c, 12.9, 5.75, "a pass has no floor", "mutedtext", "left")
