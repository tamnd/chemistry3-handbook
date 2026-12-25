"""O3, Chapter 2: bent bond."""

from _o3_02_draw import FULL, page, BACK, CENTRE, IN, math, model, np, OUT, tint, words, figure


def lobe(p, angle, long=1.75, wide=0.62, n=60):
    """The outline of one lobe that starts at p and points along the angle in degrees."""
    t = np.linspace(0, 2 * math.pi, n)
    s = (1 - np.cos(t)) / 2
    x, y = long * s, wide * np.sin(t) * (0.35 + 0.65 * s)
    a = math.radians(angle)
    return [(p[0] + u * math.cos(a) - v * math.sin(a), p[1] + u * math.sin(a) + v * math.cos(a)) for u, v in zip(x, y)]


@figure("o3-02-bent-bond", size=(FULL, 2.45), aspect="auto", kind="orbital",
        alt="Two pairs of atoms with the word model. Left, two long orbitals point at each other, and their shaded overlap "
            "lies on the line between the atoms. Right, the two orbitals point 22.5 degrees past the line, and their overlap "
            "lies above it.")
def bent_bond(c):
    page(c, FULL, 2.45)
    for x, off, name in ((0.9, 0.0, "a straight bond"), (7.7, 22.5, "a bent bond")):
        y = 2.35
        p, q = (x + 0.7, y), (x + 3.7, y)
        c.segment(p, q, color="mutedtext", width=0.9, dash="dashed")
        m = ((p[0] + q[0]) / 2, y + 1.5 * math.tan(math.radians(off)) * 0.86)
        t = np.linspace(0, 2 * math.pi, 60)
        c.polygon([(m[0] + 0.85 * math.cos(a), m[1] + 0.52 * math.sin(a)) for a in t], fill=tint(OUT, 0.55), color=None, layer=BACK)
        for o, a in ((p, off), (q, 180 - off)):
            c.polygon(lobe(o, a), color=CENTRE, width=1.4)
            c.circle(o, 0.2, fill="ink", color="ink", width=0.6)
        if off:
            c.segment(p, (p[0] + 1.62 * math.cos(math.radians(off)), y + 1.62 * math.sin(math.radians(off))), color=IN, width=1.0, dash="dashed")
            c.arc(p, 0.95, 0, off, color=IN, width=1.0)
            words(c, p[0] + 0.72, y - 0.32, "22.5°", IN, pos="right")
        words(c, x + 2.2, 0.55, name)
    model(c, 13.2, 5.75)
    words(c, 6.7, 4.75, "the line between the nuclei is dashed", "mutedtext")
