"""P4, Chapter 8, fig:pas-bond-that-breaks. Ethane, and its two halves at the pass, with the motions that become free."""

from _p4_08 import BACK, FULL, GREY, INK, PASS, SMALL, ball, math, np, page, text, turn

from chb.figlib import figure

W, H = 0.9 * FULL, 2.25
SCALE, VIEW = 0.0088, math.radians(24)


def seen(p):
    """A point (pm) on the page and its depth."""
    x, y, z = p
    return np.array([(x * math.cos(VIEW) + z * math.sin(VIEW)) * SCALE, (y + 0.12 * z) * SCALE]), z * math.cos(VIEW) - x * math.sin(VIEW)


def half(side, long, flat, turned):
    """The carbon atom and the three hydrogen atoms of one half. `long` is the C-C distance, `flat` is the lean of the C-H bonds."""
    x = side * long / 2
    dx, r = side * 109 * math.sin(math.radians(flat)), 109 * math.cos(math.radians(flat))
    return (x, 0, 0), [(x + dx, r * math.cos(a), r * math.sin(a)) for a in np.radians(np.array([0, 120, 240]) + turned)]


def molecule(c, x0, y0, long, flat):
    parts = [half(-1, long, flat, 0), half(1, long, flat, 180)]
    (a, _), (b, _) = seen(parts[0][0]), seen(parts[1][0])
    o = np.array([x0, y0])
    things = []
    for carbon, hs in parts:
        p, d = seen(carbon)
        things.append((d, "C", p))
        for h in hs:
            q, e = seen(h)
            things += [((d + e) / 2 - 1, "bond", (p, q)), (e, "H", q)]
    c.segment(tuple(a + o), tuple(b + o), color=INK if long < 200 else BACK, width=2.2, dash="solid" if long < 200 else "dashed")
    for _, what, p in sorted(things, key=lambda t: t[0]):
        if what == "bond":
            c.segment(tuple(p[0] + o), tuple(p[1] + o), color=INK, width=1.8)
        else:
            ball(c, *(p + o), 0.29 if what == "C" else 0.21, INK if what == "C" else GREY, what)
    return a + o, b + o


@figure("p4-08-bond-that-breaks", size=(W, H), kind="molecule-3d",
        alt="Left, ethane with a short bond between two carbon atoms, each with three hydrogen atoms. Right, the two halves at the pass, far apart, with a dashed line between them. Each half has two "
            "round arrows for its free turning.")
def breaks(c):
    page(c, W, H)
    molecule(c, 2.3, 2.9, 154, 19.5)
    a, b = molecule(c, 8.6, 2.9, 400, 6)
    c.arrow((4.2, 2.9), (5.3, 2.9), color=INK, width=1.2)
    text(c, 2.3, 5.2, "in the valley")
    text(c, 8.6, 5.2, "at the pass")
    for p, s in ((a, -1), (b, 1)):
        turn(c, p + np.array([0, 1.25]), p + np.array([0, 1.65]), 0.62)
        turn(c, p + np.array([s * 1.05, 0]), p + np.array([s * 1.5, 0]), 0.62)
    text(c, 2.3, 0.6, "held together", INK, size=SMALL)
    text(c, 8.6, 0.6, "each half turns by itself", PASS, size=SMALL)
