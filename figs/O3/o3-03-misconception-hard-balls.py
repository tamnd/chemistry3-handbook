"""O3, Chapter 3: misconception hard balls."""

from _o3_03_draw import FULL, page, EMPTY_INK, FULL_INK, math, np, tint, words, figure


@figure("o3-03-misconception-hard-balls", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Left, what people imagine: two hydrogen atoms as hard balls that press against each other, with small lines like "
            "sparks between them, crossed out. Right, what the shape gives: two circles of the radius 1.20 angstroms with "
            "their middles 2.32 angstroms apart, which overlap only in a thin lens.")
def misconception_hard_balls(c):
    page(c, FULL, 2.35)
    for s, ink in ((-1, FULL_INK), (1, EMPTY_INK)):
        c.circle((3.4 + s * 1.0, 3.3), 1.0, fill=tint(ink, 0.45), color=ink, width=1.3)
        words(c, 3.4 + s * 1.1, 3.3, "H", ink)
    for a in (-50, -25, 0, 25, 50, 130, 155, 180, 205, 230):
        u = np.array([math.sin(math.radians(a)), math.cos(math.radians(a))])
        c.segment(np.array([3.4, 3.3]) + 1.05 * u, np.array([3.4, 3.3]) + 1.55 * u, color="#BE123C", width=1.3)
    words(c, 3.4, 5.35, "“they bump”")
    c.segment((0.9, 1.75), (5.9, 4.85), color="#BE123C", width=1.4)
    s = 1.05
    for k, ink in ((-1, FULL_INK), (1, EMPTY_INK)):
        p = (10.0 + k * s * 1.16, 3.3)
        c.circle(p, s * 1.2, color=ink, width=1.3)
        words(c, p[0], p[1] + 0.3, "H", ink)
        c.circle(p, 0.05, fill=ink, color=ink)
    c.arrow((10.0 - s * 1.16, 3.15), (10.0 + s * 1.16, 3.15), color="ink", width=0.8, both=True)
    words(c, 10.0 - s * 1.16, 2.75, "2.32 Å")
    words(c, 10.0, 5.35, "on top, to scale: radius 1.20 Å")
    words(c, 3.4, 0.6, "what people imagine", "mutedtext")
    words(c, 10.0, 1.2, "the balls would touch at 2.40 Å:", "mutedtext")
    words(c, 10.0, 0.6, "a thin lens, 0.09 Å wide", "mutedtext")
