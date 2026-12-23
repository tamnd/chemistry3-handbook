"""Q1, Chapter 11, fig:pic-problem-twist. Ethene, flat and twisted by 90 degrees, with the two p functions."""

from _q1_11 import INK, MINUS, NARROW, PLUS, figure, math, np, page, text, tint

H = 2.9
D = np.array([0.62, 0.30])                                        # one step to the back, on the page


def lobes(c, at, axis, high):
    """A p function along `axis`: a full blue lobe and a dashed orange one."""
    u = axis / np.linalg.norm(axis)
    v = np.array([-u[1], u[0]])
    for s, col, dash in ((1, PLUS, "solid"), (-1, MINUS, "dashed")):
        pts = [at + s * high * (1 - math.cos(t)) / 2 * u + 0.33 * math.sin(t) * (1 - math.cos(t)) / 1.3 * v for t in np.linspace(0, 2 * math.pi, 60)]
        c.path(pts, closed=True, color=col, width=1.1, dash=dash, fill=tint(col, 0.75))


@figure("q1-11-problem-dihydrogen-in-carbon", size=(NARROW, H), kind="drawing",
        alt="Two drawings of ethene. Left, flat: the four hydrogen atoms lie in one level plane, and the p functions of both carbon atoms stand upright side by side, full lobe up and dashed lobe down. Right, twisted: the right half is turned by 90 degrees, its two hydrogen atoms stand one over the other, and its p function lies level, across the upright one of the left carbon atom.")
def ethene(c):
    page(c, NARROW, H)
    up = np.array([0.0, 1.0])
    for x0, name, turned in ((3.1, "flat", False), (9.6, "twisted by 90 degrees", True)):
        a, b = np.array([x0 - 1.1, 3.9]), np.array([x0 + 1.1, 3.9])
        c.segment(tuple(a), tuple(b), color=INK, width=2.0)
        for at, out, spread, axis in ((a, -1, D, up), (b, 1, up if turned else D, D if turned else up)):
            for s in (1, -1):
                h = at + np.array([(0.7 if spread is up else 1.0) * out, 0]) + s * spread * (1.15 if spread is up else 1.0)
                c.segment(tuple(at), tuple(h), color=INK, width=1.3)
                c.circle(tuple(h), 0.17, n=30, color=INK, width=0.8, fill="white")
                text(c, *h, "H", gap=0)
            lobes(c, at, axis, 1.55 if axis is up else 1.3)
            c.circle(tuple(at), 0.2, n=30, color=None, fill="#374151")
            text(c, *at, "C", "white", gap=0)
        text(c, x0, 0.95, name, size="small", gap=0)
        text(c, x0, 0.5, "$S = 0$" if turned else "$S = S_0$", gap=0, size="small")
