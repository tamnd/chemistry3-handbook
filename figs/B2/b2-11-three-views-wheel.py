"""B2, Chapter 11, fig:mtc-three-views. What you see, what the particles do, what we write."""

from _b2_11 import ELECTRON, GIBBS, PROTON, adp, atp, bend, card, heat, page, phosphate, proton, rect, round_arrow, say, tint, wall, wheel
from chb.figlib import FULL, figure

H = 2.7


@figure("b2-11-three-views-wheel", size=(FULL, H), kind="three-views",
        alt="Three panels. What you see: an open hand with wavy lines of heat above it. What the particles do: hydrogen ions stand in a crowd above "
            "a wall, and a wheel in the wall lets them through to the other side and makes ATP. What we write: a bar of 150 millivolts and a short "
            "one of 31 millivolts on top of it, together 181 millivolts.")
def draw(c):
    page(c, FULL, H)
    for x0, x1, t in ((0.15, 4.3, "what you see"), (4.5, 8.95, "what the particles do"), (9.15, 13.3, "what we write")):
        card(c, x0, 0.3, x1, 5.95)
        say(c, (x0 + x1) / 2, 6.35, t, color="mutedtext")
    skin, edge = "#F6D7B8", "#B45309"
    c.path([(1.35, 2.35), (0.75, 3.2)], color=edge, width=15)
    c.path([(1.35, 2.35), (0.75, 3.2)], color=skin, width=12.6)
    for x, y in ((1.65, 4.0), (2.1, 4.3), (2.55, 4.2), (3.0, 3.8)):
        c.path([(x, 2.5), (x, y)], color=edge, width=12.5)
        c.path([(x, 2.5), (x, y)], color=skin, width=10.1)
    c.rounded_rect(1.4, 1.35, 3.25, 2.95, 0.3, fill=skin, color=edge, width=1.2)
    rect(c, 1.63, 2.6, 3.02, 3.0, skin)
    heat(c, 2.3, 4.75, 3, 1.0)
    say(c, 2.22, 0.75, "a hand is warm")
    wall(c, 4.65, 8.8, 3.25, 4.15, 0.09, back=False)
    wheel(c, 6.55, 3.7, 0.58)
    for u, v in ((4.95, 4.75), (5.5, 5.15), (6.1, 4.8), (7.75, 4.8), (8.4, 5.1), (7.3, 5.25), (8.5, 4.6)):
        proton(c, u, v)
    c.arrow((7.18, 4.95), (7.18, 4.2), color=PROTON, width=1.5)
    c.arrow((7.02, 3.2), (7.02, 2.6), color=PROTON, width=1.5)
    round_arrow(c, 6.55, 4.12, 0.42, 150, 30)
    adp(c, 4.95, 2.7, 0.22, "")
    phosphate(c, 5.4, 2.65, 0.07, "")
    bend(c, (5.0, 2.35), (5.05, 1.75), -0.12, GIBBS, 1.4)
    atp(c, 5.2, 1.5, 0.24, "")
    say(c, 5.75, 1.45, "ATP", "right")
    say(c, 6.72, 0.75, "a wheel turns")
    s = 0.0205
    x0, y0, x1 = 10.3, 1.55, 11.3
    a, b = 150 * s, 30.8 * s
    rect(c, x0, y0, x1, y0 + a, tint(ELECTRON, 0.6), ELECTRON, 1.2)
    rect(c, x0, y0 + a, x1, y0 + a + b, tint(PROTON, 0.55), PROTON, 1.2)
    say(c, x1 + 0.15, y0 + a / 2 + 0.2, "voltage", "right", ELECTRON)
    say(c, x1 + 0.15, y0 + a / 2 - 0.25, "150 mV", "right")
    say(c, x1 + 0.15, y0 + a + b / 2 + 0.2, "pH", "right", PROTON)
    say(c, x1 + 0.15, y0 + a + b / 2 - 0.25, "31 mV", "right")
    say(c, x0 - 0.12, y0 + a + b, "181", "left")
    c.segment((9.6, y0), (12.9, y0), width=0.9)
    say(c, 11.22, 0.9, r"$\Delta p = |\Delta\psi| + 61.5\,\Delta\mathrm{pH}$")
