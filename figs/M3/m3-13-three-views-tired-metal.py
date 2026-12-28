"""M3, Chapter 13. A tired axle, the crack between its grains, and the curve of its life."""

from _crack import path_of_crack
from _m3 import CRACK, FILL, LINE, MAIN, METAL, PULL, curve, page, panel, ring, says, tint, words
from _m3_13 import logs
from _micro import cells, grains, starts

from chb.figlib import FULL, figure


@figure("m3-13-three-views-tired-metal", size=(FULL, 3.2), kind="three-views",
        alt="Three panels. What the hand holds: an axle with two wheels that looks sound. What goes on inside: grains of a metal "
            "with a short red crack that starts at the surface and has small steps. What we compute: the stress falls slowly while "
            "the number of loads grows from one thousand to ten million, and a point marks where the axle is.")
def views(c):
    page(c, FULL, 3.2)
    for k, t in enumerate(("What the hand holds", "What goes on inside", "What we compute")):
        panel(c, 0.2 + 4.42 * k, 0.75, 4.42 + 4.42 * k, 7.95, t)
    c.rounded_rect(0.75, 4.05, 3.87, 4.55, 0.1, color=LINE, width=1.4, fill=tint(METAL, 0.7), layer=FILL)
    for x in (1.15, 3.45):
        c.rounded_rect(x - 0.17, 2.9, x + 0.17, 5.7, 0.1, color=LINE, width=1.4, fill=tint(METAL, 0.45), layer=MAIN)
    c.arc((2.3, 4.3), 0.95, 35, 145, arrow="->", color=PULL, width=1.8)
    words(c, 2.31, 6.25, "it turns and turns")
    words(c, 2.31, 1.75, ["smooth, thick", "and sound?"])
    w, h = 3.5, 3.9
    polys = cells(starts(22, w, h, seed=5), w, h)
    grains(c, polys, 4.98, 2.35)
    path_of_crack(c, [(4.98, 4.35), (5.35, 4.5), (5.6, 4.3), (5.95, 4.42), (6.2, 4.25)], times=0, width=2.6)
    words(c, 6.72, 1.75, ["one small step", "with each turn"])
    at = logs(c, (9.75, 2.75, 12.65, 6.2), (1e3, 1e7), (100, 500), [(3, "$10^3$"), (5, "$10^5$"), (7, "$10^7$")], (), "number of turns", "stress")
    curve(c, lambda u, v: at(10**u, v), lambda u: 1501 * 10 ** (-0.156 * u), 3.1, 7.0, colour=PULL, width=2.2)
    ring(c, *at(3e5, 1501 * 3e5**-0.156), colour=CRACK, r=0.11)
    words(c, *at(9e5, 330), ["here", "today"], colour=CRACK)
    words(c, 11.15, 1.45, "how far is the end?")
    says(c, 13.2, 0.35, "drawn; the curve is that of an aluminium alloy")
