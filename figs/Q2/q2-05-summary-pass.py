"""Q2, Chapter 5, fig:sad-summary. The pass, the walk to it, the way down and the three proofs on one page."""
from _q2_05 import BAD, FORCE, FULL, GOOD, HYBRID, Camera, bead, card, figure, lines, np, page, patch

CAMERA = Camera(azimuth=-62, elevation=30)


@figure("q2-05-summary-pass", size=(FULL, 3.0), kind="graph",
        alt="A pass in space in the middle, with a ball on it. An orange arrow climbs to the ball along the ridge line from a guess. Two blue arrows leave it, to the start and to the product. Four cards around: walk, up along one direction and down along all others; list, one number with an i; arrows, the right atoms move; ends, start and product.")
def chart(c):
    page(c, FULL, 3.0)

    def f(x, y):
        return 0.55 * (y * y - x * x)

    place = patch(c, CAMERA, f, (6.7, 3.95), k=2.3, n=20)
    for s in (1, -1):
        p = [place(s * u, 0, 0.03) for u in np.linspace(0.14, 0.95, 24)]
        c.path(p[:-1], color=HYBRID, width=2.6)
        c.arrow(p[-3], p[-1], color=HYBRID, width=2.6)
    p = [place(0.6 * (1 - u) ** 1.4, -0.9 * (1 - u), 0.04) for u in np.linspace(0, 0.86, 24)]
    c.path(p[:-1], color=FORCE, width=2.6)
    c.arrow(p[-3], p[-1], color=FORCE, width=2.6)
    c.circle(p[0], 0.1, color=FORCE, fill="white", width=1.6)
    bead(c, place(0, 0) + np.array((0, 0.2)), 0.22)
    for x, y, color, name, words in ((0.15, 5.35, FORCE, "The walk", ("up along one direction,", "down along all others")),
                                     (9.35, 5.35, BAD, "The list", ("one number with an i,", "750i, and no second one")),
                                     (0.15, 0.25, GOOD, "The arrows", ("the right atoms move",)),
                                     (9.35, 0.25, HYBRID, "The way down", ("one end is the start,", "the other the product"))):
        n = len(words)
        card(c, x, y, x + 3.9, y + 1.0 + 0.45 * n + (0.45 if n == 1 else 0), color=color, width=1.2)
        lines(c, x + 1.95, y + 1.5, name, color=color)
        lines(c, x + 1.95, y + 1.0, *words)
    lines(c, 6.7, 0.65, "height over the valley:", "the barrier of the method")
