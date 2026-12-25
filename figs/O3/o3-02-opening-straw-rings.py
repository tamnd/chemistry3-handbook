"""O3, Chapter 2: opening straw rings."""

from _o3_02_draw import FULL, page, IN, math, np, ring, straws, words, figure


SIDE = 2.5


def wish(c, points, k, reach=1.3):
    """Dashed lines at one corner that open by 109.5 degrees."""
    o = np.asarray(points[k])
    a = math.degrees(math.atan2(*(np.mean(points, axis=0) - o)[::-1]))
    for s in (-1, 1):
        t = math.radians(a + s * 109.4712 / 2)
        c.segment(o + 0.15 * np.array([math.cos(t), math.sin(t)]), o + reach * np.array([math.cos(t), math.sin(t)]), color=IN, width=1.1, dash="dashed")


def chair(x, y, side, tilt=16.0, turn=-13.0):
    r, z = side * math.sqrt(8 / 9), side / 6
    t = math.radians(tilt)
    out = []
    for k in range(6):
        a = math.radians(60 - 60 * k + turn)
        out.append((x + r * math.cos(a), y + (-z if k % 2 else z) * math.cos(t) + r * math.sin(a) * math.sin(t)))
    return out


@figure("o3-02-opening-straw-rings", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Three rings from paper straws of one length, with a bent wire in each corner. The ring of three has corners of "
            "60 degrees. Dashed lines at its upper corner show how wide a free joint of 109.5 degrees opens. In the ring of "
            "four the corners have 90 degrees, with the same dashed lines at one corner. The ring of six folds and has 109.5 "
            "degrees, so nothing is bent.")
def opening_straw_rings(c):
    page(c, FULL, 2.35)
    base = 1.75
    for n, x, k in ((3, 2.1, 1), (4, 5.95, 2)):
        p = ring(n, x, base + SIDE / 2 / math.tan(math.pi / n), SIDE)
        straws(c, p, 0.2, 0.22)
        wish(c, p, k)
    straws(c, chair(10.6, base + 1.15, SIDE), 0.2, 0.22)
    for x, a, t in ((2.1, "60°", "each joint gives way by 49.5°"), (5.95, "90°", "by 19.5°"), (10.6, "109.5°", "nothing to bend")):
        words(c, x, 1.05, a)
        words(c, x, 0.55, t, "mutedtext")
