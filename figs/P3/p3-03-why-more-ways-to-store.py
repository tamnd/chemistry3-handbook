"""P3, Chapter 3, fig:tab-store. Where the heat goes: nitrogen flies and tumbles, and ammonia bends too."""

import math

from _p3_03 import GREY, HEAT, STOCK, page, rect, tint, words

from chb.figlib import FULL, figure, particles

COLOURS = "real"


def turn(c, x, y, r, a0, a1):
    p = [(x + r * math.cos(math.radians(a0 + (a1 - a0) * k / 24)), y + r * math.sin(math.radians(a0 + (a1 - a0) * k / 24))) for k in range(25)]
    c.path(p[:-2], color=HEAT, width=1.6)
    c.arrow(p[-4], p[-1], color=HEAT, width=1.6)


def umbrella(c, x, y, s, up, faint=False):
    """Ammonia from the side: nitrogen above and three hydrogen atoms below, as an umbrella that is more or less open."""
    drop = 0.62 if not up else 0.2
    wide = 0.72 if not up else 0.92
    for d in (-1, 0.15, 1):
        q = (x + s * wide * d, y - s * (drop + (0.18 if d == 0.15 else 0)))
        c.segment((x, y), q, color="muted" if faint else "ink", width=2.0)
    for d in (-1, 0.15, 1):
        q = (x + s * wide * d, y - s * (drop + (0.18 if d == 0.15 else 0)))
        c.circle(q, 0.17 * s / 0.8, n=30, fill="white", color="muted" if faint else "ink", width=0.8)
    c.circle((x, y), 0.26 * s / 0.8, n=30, fill=tint("#0353C9", 0.6 if faint else 0), color="ink", width=0.8)


@figure("p3-03-why-more-ways-to-store", size=(FULL, 2.85), aspect="auto", kind="particles",
        alt="Two rows and three columns. Nitrogen flies and tumbles, and the third cell says that it does not shake yet. Ammonia flies, tumbles, and bends its three "
            "hydrogen atoms up and down like an umbrella.")
def store(c):
    page(c, FULL, 2.85)
    xs = (3.6, 7.3, 11.3)
    for x, t in zip(xs, ("flies", "tumbles", "bends or shakes")):
        words(c, x, 6.9, t, STOCK)
    for y, name in ((5.1, "nitrogen"), (2.0, "ammonia")):
        words(c, 1.75, y, name, pos="left")
        for x in xs:
            w = 1.6 if x < 11 else 1.95
            rect(c, x - w, y - 1.4, x + w, y + 1.4, tint(GREY, 0.95), GREY, 0.7)
    y = 5.1
    particles.molecule(c, (2.95, y), "N2", r=0.36, turn=20)
    c.arrow((3.65, y + 0.12), (4.85, y + 0.5), color=HEAT, width=1.8)
    particles.molecule(c, (7.3, y), "N2", r=0.36, turn=30)
    turn(c, 7.3, y, 0.95, 60, 170)
    turn(c, 7.3, y, 0.95, 240, 350)
    words(c, 11.3, y + 0.3, "hardly, below 700 K", GREY)
    words(c, 11.3, y - 0.3, "the bond is stiff", GREY)
    y = 2.3
    umbrella(c, 3.0, y, 0.72, False)
    c.arrow((3.85, y - 0.1), (4.95, y + 0.3), color=HEAT, width=1.8)
    umbrella(c, 7.3, y, 0.72, False)
    turn(c, 7.3, y - 0.3, 1.02, 50, 130)
    turn(c, 7.3, y - 0.3, 1.02, 230, 310)
    umbrella(c, 11.3, y + 0.35, 0.85, True, faint=True)
    umbrella(c, 11.3, y + 0.35, 0.85, False)
    for d in (-1, 1):
        c.arrow((11.3 + 1.15 * d, y - 0.25), (11.3 + 1.3 * d, y + 0.35), color=HEAT, width=1.6, both=True)
    words(c, 11.3, 0.85, "more, the hotter it is", HEAT, size="footnotesize")
