"""O3, Chapter 7, fig:ham-three-views. The flasks, the pass and the line."""

from _o3_07 import (
    FILL, FULL, HEIGHT_NINE, NINE, PULL, RATE_NAME, RHO_NINE, RICH, SIGMA_NAME, dot, figure, flask, graph, line, name, page, ring,
    say, tint,
)

HALF = {g: 36 * 81.7 / k for g, k in (("OCH3", 17.5), ("H", 81.7), ("NO2", 8480))}       # hours, with a day and a half for the plain ester
assert round(HALF["OCH3"] / 24) == 7 and round(HALF["NO2"] * 60) == 21


@figure("o3-07-three-views-hammett", size=(FULL, 2.6), aspect="auto", kind="three-views",
        alt="Three parts. Left: three flasks with the times in which half of the ester is gone, 7 days with para OCH3, a day and a half with "
            "no guest, 20 minutes with para NO2. Middle: the pass with a minus on the oxygen atom beside the ring and the nitro group on the "
            "far side. Right: nine points on a rising line of the logarithm of the rate against sigma.")
def three_views(c):
    page(c, FULL, 2.6)
    for x in (4.45, 9.0):
        c.segment((x, 0.3), (x, 6.2), color="muted", width=0.5)
    for x, t in ((2.2, "what one sees"), (6.7, "what the particles do"), (11.3, "what we write")):
        say(c, x, 6.15, t, "mutedtext")
    for x, p, g, words in ((0.8, "p", "OCH3", "7 days"), (2.2, "", "H", "1.5 days"), (3.6, "p", "NO2", "20 min")):
        say(c, x, 4.85, name(p, g))
        flask(c, x, 2.75, h=1.65)
        say(c, x, 2.1, words, "accent")
    say(c, 2.2, 1.2, "until half of the", "mutedtext")
    say(c, 2.2, 0.75, "ester is gone", "mutedtext")
    d, at = ring(c, "pass", 6.72, 3.5, para="NO2", bond=0.43, middle=True, colours={8: RICH, 24: PULL})
    c.circle((at(8)[0] + 0.05, at(8)[1]), 0.34, fill=tint(RICH, 0.8), color=None, layer=FILL)
    c.arrow((at(1)[0] - 0.05, at(1)[1] + 1.35), (at(4)[0], at(1)[1] + 1.35), color=PULL, width=1.0)
    say(c, 6.7, 1.2, "a minus builds up,", "mutedtext")
    say(c, 6.7, 0.75, "the guest pulls at it", "mutedtext")
    f = graph(c, (9.9, 1.45, 13.0, 5.0), (-0.4, 0.9), (-1, 2.3), SIGMA_NAME, RATE_NAME, [0], [0], xd=0, yd=0, grid=False, low=0.7)
    line(c, f, RHO_NINE, HEIGHT_NINE, -0.36, 0.86)
    for s, v in NINE:
        dot(c, f, s, v, r=0.07)
