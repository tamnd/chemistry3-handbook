"""P3, Chapter 11, fig:osm-summary. The chapter on one page: one lower line, four results."""

from _p3_11 import BRINE, HEAT, ICE, POOL, SALT_WATER, STEAM, STEEL, SUGAR, WATER, arrowhead, ion, page, places, rect, sieve, tube, words

from chb.figlib import FULL, figure


@figure("p3-11-summary-salt-on-the-road", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="In the middle at the top two levels: the potential of water in pure water and, lower, in salt water. Four arrows go from there to four pictures. Ice in brine: melts below 0 degrees. A pot with steam: boils above 100 degrees. A U-tube with a wall: one side rises. A piston on sea water: water comes out.")
def summary(c):
    page(c, FULL, 3.6)
    c.rounded_rect(2.9, 6.2, 10.5, 9.0, 0.2, color="muted", width=0.9, fill="white")
    c.segment((3.3, 8.35), (6.0, 8.35), color=WATER, width=2.8)
    words(c, 6.2, 8.35, "pure water", WATER, pos="right")
    c.segment((3.3, 7.2), (6.0, 7.2), color=BRINE, width=2.8)
    words(c, 6.2, 7.2, "with dissolved particles", BRINE, pos="right")
    arrowhead(c, (4.65, 8.27), (4.65, 7.3), BRINE, 1.8)
    words(c, 4.85, 7.78, r"$-RT\,\ln a_\mathrm{w}$", BRINE, pos="right")
    words(c, 6.7, 6.6, r"$\mu$ of the water", "mutedtext")
    for k, (name, say) in enumerate((("at the ice", "melts below 0 °C"), ("at the steam", "boils above 100 °C"), ("at a wall", "one side rises"), ("in the sea", "press, and water comes"))):
        x = 1.75 + 3.31 * k
        c.rounded_rect(x - 1.55, 0.95, x + 1.55, 5.35, 0.15, color="muted", width=0.8, fill="white")
        arrowhead(c, (4.4 + 1.55 * k, 6.15), (x, 5.42), "muted", 1.2)
        words(c, x, 4.95, name)
        words(c, x, 0.5, say, (ICE, HEAT, SUGAR, WATER)[k], size="footnotesize")
        if k == 0:
            rect(c, x - 1.2, 1.4, x + 1.2, 2.3, SALT_WATER, BRINE, 0.9)
            c.path([(x - 0.75, 1.75), (x + 0.6, 1.65), (x + 0.8, 3.3), (x - 0.1, 3.9), (x - 0.85, 3.2)], closed=True, fill="#D3DEF8", color=ICE, width=1.2)
            words(c, x, 2.7, "ice", ICE)
            for i, (u, v) in enumerate(((x - 1.0, 1.62), (x + 1.0, 2.0), (x - 0.97, 2.08), (x + 0.98, 1.6))):
                ion(c, u, v, 0.11, i % 2 == 0)
        elif k == 1:
            rect(c, x - 0.95, 1.65, x + 0.95, 2.75, SALT_WATER, None)
            c.path([(x - 0.95, 3.2), (x - 0.95, 1.65), (x + 0.95, 1.65), (x + 0.95, 3.2)], color="ink", width=1.6)
            for d in (-0.5, 0, 0.5):
                c.path([(x + d, 3.0), (x + d + 0.14, 3.4), (x + d - 0.14, 3.85), (x + d, 4.3)], color=STEAM, width=1.4, smooth=True)
            for i, (u, v) in enumerate(places(6, (x - 0.75, 1.85, x + 0.75, 2.55), 0.36, seed=91)):
                ion(c, u, v, 0.12, i % 2 == 0)
            for d in (-0.5, 0, 0.5):
                c.path([(x + d - 0.13, 1.2), (x + d, 1.55), (x + d + 0.13, 1.2)], closed=True, fill=HEAT, color=None)
        elif k == 2:
            tube(c, x, 1.25, 1.0, 1.35, 2.75, 3.3, half=0.72, bore=0.52, pores=4)
        else:
            rect(c, x - 1.3, 2.1, x - 0.1, 3.3, POOL, None)
            rect(c, x - 0.1, 2.1, x + 0.75, 3.3, SALT_WATER, None)
            c.path([(x + 1.05, 3.3), (x - 1.3, 3.3), (x - 1.3, 2.1), (x + 1.05, 2.1)], color="ink", width=1.4)
            sieve(c, x - 0.1, 2.1, 3.3, 4)
            rect(c, x + 0.6, 2.13, x + 0.8, 3.27, STEEL, "ink", 0.8)
            arrowhead(c, (x + 1.45, 2.7), (x + 0.85, 2.7), HEAT, 2.0)
            arrowhead(c, (x + 0.35, 2.7), (x - 0.75, 2.7), WATER, 1.8)
            for i, (u, v) in enumerate(((x + 0.18, 2.35), (x + 0.42, 3.05), (x + 0.12, 3.05), (x + 0.42, 2.33))):
                ion(c, u, v, 0.1, i % 2 == 0)
