"""O3, Chapter 12: freedom lost before."""

from _o3_12_draw import FULL, page, ACID, CENTRE, IN, math, np, OUT, tint, words, figure


@figure("o3-12-freedom-lost-before", size=(FULL, 2.55), aspect="auto", kind="particles",
        alt="Left, two separate molecules. Each has three straight arrows for its ways to go and three curved arrows for its "
            "turns. Right, the two molecules touch and are one body with three straight arrows and three curved ones only.")
def freedom_lost_before(c):
    page(c, FULL, 2.55)
    def ways(x, y, r, ink):
        for a in (0, 90, 215):
            u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
            c.arrow(np.array([x, y]) + r * u, np.array([x, y]) + (r + 0.75) * u, color=ink, width=1.3)
            o, n = np.array([x, y]) + (r + 0.45) * u, np.array([-u[1], u[0]])
            t = np.radians(np.linspace(-150, 130, 40))
            loop = [o + 0.1 * math.cos(k) * u + 0.3 * math.sin(k) * n for k in t]
            c.path(loop, color=ACID, width=1.1, layer=4)
            c.arrow(loop[-4], loop[-1], color=ACID, width=1.1)
    for x, y, ink in ((2.0, 3.5, IN), (5.5, 3.1, OUT)):
        c.circle((x, y), 0.55, fill=tint(ink, 0.5), color=ink, width=1.0, layer=3)
        ways(x, y, 0.55, "ink")
    c.arrow((7.35, 3.3), (8.45, 3.3), color="ink", width=1.4)
    for x, y, ink in ((10.35, 3.3, IN), (11.4, 3.3, OUT)):
        c.circle((x, y), 0.55, fill=tint(ink, 0.5), color=ink, width=1.0, layer=3)
    ways(10.875, 3.3, 1.1, "ink")
    words(c, 3.75, 5.9, "two free molecules")
    words(c, 10.9, 5.9, "one pair")
    words(c, 3.75, 0.95, "go: 3 + 3, turn: 3 + 3")
    words(c, 10.9, 0.95, "go: 3, turn: 3")
    words(c, 3.75, 0.4, "12 ways", CENTRE)
    words(c, 10.9, 0.4, "6 ways; 6 are small shakes now", CENTRE)
