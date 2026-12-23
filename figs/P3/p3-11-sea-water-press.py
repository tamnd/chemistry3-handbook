"""P3, Chapter 11, fig:osm-sea. Sea water under a piston, at three pressures, at a wall with drinking water behind it."""

from _p3_11 import BRINE, HEAT, POOL, SALT_WATER, STEEL, WATER, arrowhead, ion, page, places, rect, sieve, words

from chb.figlib import FULL, figure


@figure("p3-11-sea-water-press", size=(FULL, 3.0), aspect="auto", kind="apparatus",
        alt="Three vessels one over the other. In each, drinking water is on the left, a wall with holes in the middle, sea water with ions on the right and a piston at the right end. At 10 bar water goes to the right, at 26 bar nothing moves, at 50 bar water goes to the left, out of the sea water.")
def sea(c):
    page(c, FULL, 3.0)
    words(c, 3.0, 7.2, "drinking water", WATER)
    words(c, 6.6, 7.2, "sea water", BRINE)
    for k, (p, end, words_) in enumerate(((10, 8.7, "water goes into the sea water"), (26, 8.4, "nothing moves"), (50, 7.9, "water comes out of the sea water"))):
        y = 5.15 - 2.25 * k
        rect(c, 1.3, y, 4.8, y + 1.45, POOL, None)
        rect(c, 4.8, y, end, y + 1.45, SALT_WATER, None)
        for i, (u, v) in enumerate(places(10, (5.2, y + 0.25, end - 0.3, y + 1.2), 0.42, seed=41 + k)):
            ion(c, u, v, 0.15, i % 2 == 0)
        c.path([(1.3, y + 1.45), (1.3, y), (9.4, y)], color="ink", width=1.5)
        c.segment((1.3, y + 1.45), (9.4, y + 1.45), color="ink", width=1.5)
        sieve(c, 4.8, y, y + 1.45, 5)
        rect(c, end, y + 0.04, end + 0.28, y + 1.41, STEEL, "ink", 0.9)
        long = 0.35 + 0.021 * p
        arrowhead(c, (end + 0.38 + long, y + 0.72), (end + 0.34, y + 0.72), HEAT, 1.4 + 0.02 * p)
        words(c, 10.0, y + 1.0, f"{p} bar", HEAT, pos="right")
        words(c, 10.0, y + 0.45, ("less than Π", "equal to Π", "more than Π")[k].replace("Π", r"$\Pi$"), "mutedtext", pos="right", size="footnotesize")
        if k == 0:
            arrowhead(c, (4.1, y + 0.72), (5.5, y + 0.72), WATER, 2.0)
        elif k == 2:
            arrowhead(c, (5.5, y + 0.72), (4.0, y + 0.72), WATER, 2.6)
        words(c, 5.35, y - 0.32, words_, size="footnotesize")
