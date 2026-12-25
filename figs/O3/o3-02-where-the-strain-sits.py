"""O3, Chapter 2: where the strain sits."""

from _o3_02_draw import FULL, page, box, GREY, IN, math, model, np, OUT, SMALL_RING, tint, words, figure


@figure("o3-02-where-the-strain-sits", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Three frames with the word model. Angles: two bonds at a corner bent together. Twist: two hydrogen atoms that "
            "hide two behind them. Crowding: two hydrogen atoms that touch across a ring. Three arrows lead to a box at the "
            "right with the sum, and only this sum comes from a flame.")
def where_the_strain_sits(c):
    page(c, FULL, 2.35)
    names = ["angles", "twist", "crowding"]
    for k, t in enumerate(names):
        x = 0.2 + 3.05 * k
        c.rounded_rect(x, 1.35, x + 2.75, 5.1, 0.1, color=GREY, width=0.8, dash="dashed")
        words(c, x + 1.375, 1.75, t)
        if k < 2:
            words(c, x + 2.9, 3.2, "+")
    words(c, 11.85, 5.4, "from the flame", IN)
    x, y = 1.575, 2.6
    for s in (-1, 1):
        c.segment((x, y), (x + s * 0.55, y + 1.55), color=SMALL_RING, width=2.0)
        c.segment((x, y), (x + s * 0.98, y + 1.32), color="mutedtext", width=1.0, dash="dashed")
        c.arrow((x + s * 1.08, y + 1.75), (x + s * 0.62, y + 1.92), color="ink", width=0.9)
    x, y = 4.625, 3.35
    c.circle((x, y), 0.45, color=GREY, width=1.6)
    for a in (90, 210, 330):
        for d, s0, ink, w in ((9, 0.45, GREY, 1.6), (0, 0.0, "ink", 2.0)):
            t = math.radians(a + d)
            e = np.array([math.cos(t), math.sin(t)])
            c.segment(np.array([x, y]) + s0 * e, np.array([x, y]) + 1.15 * e, color=ink, width=w)
    x, y = 7.675, 3.3
    for s in (-1, 1):
        c.segment((x + s * 1.1, y - 0.75), (x + s * 0.42, y + 0.1), color="ink", width=1.6)
        c.circle((x + s * 0.4, y + 0.25), 0.46, fill=tint(OUT, 0.8), color=OUT, width=1.0)
        words(c, x + s * 0.4, y + 0.25, "H")
    words(c, 9.65, 3.2, "=")
    box(c, 11.7, 3.2, 3.0, 1.9, ["one sum", "115.4 kJ/mol", "for cyclopropane"], IN, strong=True, line=0.48)
    model(c, 9.05, 5.4)
    words(c, 6.7, 0.7, "How the sum is shared among the three, no flame can tell.", "mutedtext")
