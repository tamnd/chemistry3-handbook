"""B2, Chapter 7, fig:cit-problem-cut. The short cut of the young plant through the circle."""

from _b2_07 import ACCENT, FULL, LABEL, SMALL, figure, page, polar, road, say, tray

H = 3.0
X, Y, R = 6.4, 3.75, 2.55


@figure("b2-07-problem-short-cut", size=(FULL, H), kind="mechanism",
        alt="A ring of stations with the number of their carbon atoms. An acetyl group, 2, and oxaloacetate, 4, give citrate, 6, then isocitrate, 6. An enzyme cuts it into succinate, 4, which goes out to sugar, and glyoxylate, 2. A second acetyl group, 2, joins glyoxylate and gives malate, 4, and malate gives oxaloacetate again and fills one tray NADH. The part of the ring that is left out is pale and dashed.")
def draw(c):
    page(c, FULL, H)
    st = (("citrate", 6, 60), ("isocitrate", 6, 10), ("malate", 4, 180), ("oxaloacetate", 4, 125))
    for a, b in ((118, 70), (52, 17), (173, 134)):
        road(c, X, Y, R, a, b, ACCENT, 2.2)
    road(c, X, Y, R, 1, -170, "#CDD2D8", 1.4, dash="dashed")
    for name, n, a in st:
        p = polar(X, Y, R, a)
        c.circle(p, 0.27, fill="white", color=ACCENT, width=1.4)
        say(c, *p, f"{n}")
        q = polar(X, Y, R + 0.42, a)
        say(c, q[0], q[1] + (0.12 if a in (60, 125) else 0), name, "right" if q[0] > X else "left")
    iso, mal = polar(X, Y, R, 10), polar(X, Y, R, 180)
    g = (6.6, 3.15)
    c.path([(iso[0] - 0.3, iso[1] - 0.1), (g[0] + 0.4, g[1] + 0.1)], color=ACCENT, width=2.2, arrow="->")
    c.circle(g, 0.27, fill="white", color=ACCENT, width=1.4)
    say(c, *g, "2")
    say(c, g[0], g[1] - 0.52, "glyoxylate")
    c.path([(g[0] - 0.35, g[1] + 0.08), (mal[0] + 0.33, mal[1] - 0.04)], color=ACCENT, width=2.2, arrow="->")
    s = (10.4, 2.6)
    c.path([(iso[0] + 0.1, iso[1] - 0.33), (iso[0] + 0.35, 2.75), (s[0] - 0.35, s[1])], color=ACCENT, width=2.2, arrow="->")
    c.circle(s, 0.27, fill="white", color=ACCENT, width=1.4)
    say(c, *s, "4")
    say(c, s[0], s[1] - 0.52, "succinate, to sugar")
    for (x, y), q, side in (((6.1, 7.15), polar(X, Y, R + 0.1, 95), "top"), ((5.2, 4.75), (5.0, 3.55), "in")):
        c.circle((x, y), 0.24, fill="white", color=LABEL, width=1.4)
        say(c, x, y, "2", color=LABEL)
        c.path([(x - 0.03, y - 0.27), q], color=LABEL, width=1.5, arrow="->")
        say(c, x + 0.35, y, "acetyl", "right", LABEL)
        assert side
    p = polar(X, Y, R + 0.1, 154)
    c.path([p, (p[0] - 0.8, p[1] + 0.3)], width=1.1, arrow="->")
    tray(c, p[0] - 1.15, p[1] + 0.4, True, r=0.27)
    say(c, 6.4, 0.75, "left out", color="mutedtext", size=SMALL)
