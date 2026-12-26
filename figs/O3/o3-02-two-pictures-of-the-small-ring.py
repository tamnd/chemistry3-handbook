"""O3, Chapter 2: two pictures of the small ring."""

from _o3_02_draw import FULL, page, CENTRE, IN, lines, math, model, np, ring, tint, words, figure


def oval(o, angle, a, b, n=48):
    t = np.linspace(0, 2 * math.pi, n)
    w = math.radians(angle)
    return [(o[0] + a * math.cos(s) * math.cos(w) - b * math.sin(s) * math.sin(w), o[1] + a * math.cos(s) * math.sin(w) + b * math.sin(s) * math.cos(w)) for s in t]


@figure("o3-02-two-pictures-of-the-small-ring", size=(FULL, 2.75), aspect="auto", kind="orbital",
        alt="Two pictures of one ring of three carbon atoms, with the word model over each. Left, three bonds that bow "
            "outward along the sides of the triangle. Right, three orbitals that meet in the middle of the triangle, and "
            "three p orbitals that lie along its edge, each with a plus lobe "
            "and a minus lobe. At two sides the lobes that touch have the same sign, at the lowest side they do not.")
def two_pictures_of_the_small_ring(c):
    page(c, FULL, 2.75)
    for x in (3.0, 10.2):
        p = [np.array(v) for v in ring(3, x, 2.95, 2.6)]
        mid = np.array([x, 2.95])
        for k in range(3):
            c.segment(p[k], p[(k + 1) % 3], color="mutedtext", width=0.8, dash="dashed")
        if x < 5:
            for k in range(3):
                a, b = p[k], p[(k + 1) % 3]
                m = (a + b) / 2
                u = (m - mid) / np.linalg.norm(m - mid)
                w = math.degrees(math.atan2(*(b - a)[::-1]))
                c.polygon(oval(m + 0.33 * u, w, 1.18, 0.36), fill=tint(CENTRE, 0.6), color=CENTRE, width=1.3)
        else:
            for k in range(3):
                u = (mid - p[k]) / np.linalg.norm(mid - p[k])
                w = math.degrees(math.atan2(*u[::-1]))
                c.polygon(oval(p[k] + 0.62 * u, w, 0.6, 0.3), fill=tint(CENTRE, 0.6), color=CENTRE, width=1.3)
                v = np.array([-u[1], u[0]]) * (-1 if k == 1 else 1)      # the top one round, so that two sides agree
                for s, ink, sign in ((1, "#BE123C", "+"), (-1, IN, "$-$")):
                    o = p[k] + s * 0.52 * v - 0.08 * u
                    c.polygon(oval(o, w + 90, 0.45, 0.27), fill=tint(ink, 0.7), color=ink, width=1.1)
                    words(c, o[0], o[1], sign, ink)
        for q in p:
            c.circle(q, 0.15, fill="ink", color="ink", width=0.6)
        model(c, x + 0.45, 6.5)
    words(c, 3.0, 0.6, "three bent bonds")
    lines(c, 10.2, 0.6, ["three orbitals into the middle,", "three p orbitals along the edge"])
