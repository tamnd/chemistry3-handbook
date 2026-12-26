"""O3, Chapter 12: rope of different length."""

from _o3_12 import rows
from _o3_12_draw import FULL, page, ACID, CENTRE, FREE, GREY, lines, math, np, tint, words, figure


@figure("o3-12-rope-of-different-length", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Two groups, an orange one with an acid and a blue one with a partner, on one chain of balls. Left the chain has "
            "two links and the groups look away from each other. In the middle it has five and the groups touch. Right it has "
            "sixteen and winds about in a large dashed circle.")
def rope_of_different_length(c):
    page(c, FULL, 2.55)
    def beads(points, first, last):
        c.path(points, color=GREY, width=2.0, layer=2)
        for p in points[1:-1]:
            c.circle(p, 0.12, fill="#E5E7EB", color=GREY, width=0.8, layer=3)
        for p, ink, a in ((points[0], ACID, first), (points[-1], FREE, last)):
            c.circle(p, 0.34, fill=tint(ink, 0.6), color=ink, width=1.1, layer=4)
            u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
            c.circle(np.array(p) + 0.34 * u, 0.1, fill=ink, color=ink, width=0.5, layer=5)
    beads([(1.35, 3.3), (1.95, 2.65), (2.7, 2.65), (3.3, 3.3)], 130, 50)
    t = np.radians(np.linspace(118, 422, 9))
    ring = [(6.8 + 1.0 * math.cos(a), 3.1 + 1.0 * math.sin(a)) for a in t]
    ring[0], ring[-1] = (6.4, 4.1), (7.2, 4.1)
    beads(ring, 0, 180)
    wander = [(10.35, 3.6), (10.1, 3.0), (10.5, 2.5), (11.05, 2.3), (11.3, 1.8), (11.85, 1.75), (12.2, 2.2), (12.0, 2.75), (11.5, 2.95), (11.4, 3.5), (11.75, 3.95), (11.45, 4.45),
              (11.9, 4.75), (12.4, 4.45), (12.75, 3.95), (12.6, 3.4), (12.8, 2.9)]
    c.circle((11.45, 3.2), 1.95, color=GREY, width=0.8, dash="dashed", layer=1)
    beads(wander, 120, -60)
    for x, title, rows in ((2.3, "too short", ["the groups cannot touch,", "or the angles bend"]), (6.8, "right", ["the groups stand", "face to face"]), (11.45, "too long", ["a large space", "to get lost in"])):
        words(c, x, 5.75, title, CENTRE if title == "right" else "ink")
        lines(c, x, 0.7, rows, "mutedtext")
