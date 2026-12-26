"""B2, Chapter 7, fig:cit-three-views. What a vessel shows, what the molecules do, and how we write it."""

from _b2_07 import ELECTRON, FULL, LABEL, SMALL, bend, carbon, figure, lines, page, polar, road, say, tray

H = 2.7


@figure("b2-07-three-views-circle", size=(FULL, H), kind="three-views",
        alt="Three panels. Seen: a closed vessel of glass with a gauge whose level climbs, because the tissue takes up oxygen. Molecules: a molecule with two marked and four plain carbon atoms gives two electrons to an empty tray, which is full then. Written: a square of four arrows, with an acetyl group going in and carbon dioxide and full trays coming out.")
def draw(c):
    page(c, FULL, H)
    for k, t in enumerate(("what the eye sees", "what the molecules do", "how we write it")):
        c.rounded_rect(0.1 + 4.45 * k, 0.1, 4.4 + 4.45 * k, 6.0, 0.12, color="#D5D9DE", width=0.8)
        say(c, 2.25 + 4.45 * k, 6.4, t, color="mutedtext")
    # the vessel
    c.path([(1.2, 4.1), (1.2, 3.55), (0.55, 2.2), (0.55, 1.95), (0.8, 1.75), (2.0, 1.75), (2.25, 1.95), (2.25, 2.2), (1.6, 3.55), (1.6, 4.1)], width=1.2)
    c.rounded_rect(1.1, 4.0, 1.7, 4.3, 0.05, fill="#9CA3AF", width=0.9)
    c.polygon([(0.6, 2.3), (0.56, 1.98), (0.8, 1.79), (2.0, 1.79), (2.24, 1.98), (2.2, 2.3)], fill="#DBEAFE", color="#93C5FD", width=0.6)
    for x, y in ((1.1, 2.02), (1.45, 2.1), (1.75, 1.98)):
        c.circle((x, y), 0.1, fill="#FCA5A5", color="#B91C1C", width=0.7)
    c.path([(1.6, 3.8), (3.0, 3.8), (3.0, 1.9)], width=1.0)
    c.path([(1.6, 3.6), (2.8, 3.6), (2.8, 1.9)], width=1.0)
    c.polygon([(2.8, 1.9), (3.0, 1.9), (3.0, 3.0), (2.8, 3.0)], fill=ELECTRON, color=ELECTRON, width=0.5)
    for k in range(6):
        c.segment((3.1, 1.95 + 0.3 * k), (3.25, 1.95 + 0.3 * k), width=0.6)
    c.arrow((3.6, 2.1), (3.6, 3.1), color=ELECTRON, width=1.5)
    lines(c, 2.25, 1.15, ["The level climbs:", "oxygen is taken up."], size=SMALL, line=0.4)
    # the molecules
    x0 = 5.2
    for k in range(6):
        carbon(c, x0 + 0.45 * k, 4.6, k > 3)
        if k:
            c.segment((x0 - 0.45 + 0.45 * k + (0.2 if k > 4 else 0.14), 4.6), (x0 + 0.45 * k - (0.2 if k > 3 else 0.14), 4.6), width=1.0)
    say(c, 6.3, 5.2, "gives electrons", size=SMALL)
    tray(c, 5.6, 2.45, False, r=0.36)
    tray(c, 7.6, 2.45, True, r=0.36)
    c.arrow((6.1, 2.45), (7.1, 2.45), width=1.0)
    bend(c, (6.2, 4.3), (6.55, 2.65), 0.35, ELECTRON, 1.5)
    say(c, 6.95, 3.5, r"$2\,\mathrm{e^-}$", "right", ELECTRON)
    lines(c, 6.7, 1.15, ["Two at a time,", "on trays."], size=SMALL, line=0.4)
    # the circle
    X, Y, R = 11.15, 3.35, 1.0
    for k in range(4):
        road(c, X, Y, R, 125 - 90 * k, 55 - 90 * k, width=1.5)
        c.circle(polar(X, Y, R, 135 - 90 * k), 0.09, fill="black", width=0.6)
    c.path([(X, 5.2), (X, 4.5)], color=LABEL, width=1.8, arrow="->")
    say(c, X, 5.5, "acetyl", color=LABEL)
    c.path([(X + 1.12, Y), (X + 1.75, Y)], arrow="->", width=1.2)
    say(c, X + 1.62, Y - 0.42, r"$\mathrm{CO_2}$")
    c.path([(X - 1.12, Y), (X - 1.6, Y)], arrow="->", color=ELECTRON, width=1.2)
    tray(c, X - 1.75, Y - 0.6, True, r=0.24, words="")
    lines(c, 11.15, 1.15, ["The same helper", "comes back."], size=SMALL, line=0.4)
