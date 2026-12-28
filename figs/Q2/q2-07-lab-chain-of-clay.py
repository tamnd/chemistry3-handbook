"""Q2, Chapter 7, fig:cnf-lab-chain. The chain of clay: neighbours 6.0 cm apart, corners of 109.5 degrees. Left all in one plane, right with the first bond turned by 60 degrees."""
from _q2_07 import EXACT, FIELD, FULL, GREY, HYBRID, INK, chain, dist, figure, lines, np, page, tint, words

K = 6.0 / 1.53


def clay(c, atoms, at, scale, turn, tilt):
    a, b = np.radians(turn), np.radians(tilt)
    mid = np.mean([p for _, p in atoms], axis=0)
    out = []
    for _, p in atoms:
        x, y, z = np.array(p) - mid
        u, w = x * np.cos(a) + z * np.sin(a), -x * np.sin(a) + z * np.cos(a)
        out.append((at[0] + scale * u, at[1] + scale * (y * np.cos(b) - w * np.sin(b)), y * np.sin(b) + w * np.cos(b)))
    for i in sorted(range(4), key=lambda i: out[i][2] + out[i + 1][2]):
        c.segment(out[i][:2], out[i + 1][:2], color=FIELD, width=1.8)
    for i in sorted(range(5), key=lambda i: out[i][2]):
        c.circle(out[i][:2], 0.3, color=INK, fill=tint(GREY, 0.75), width=0.9)
        words(c, out[i][0], out[i][1], str(i + 1))
    return [p[:2] for p in out]


def strip(c, p, q, text, color, off):
    """A strip of paper beside the line from p to q."""
    p, q = np.array(p), np.array(q)
    u = (q - p) / np.linalg.norm(q - p)
    n = np.array([-u[1], u[0]])
    a, b = p + off * n, q + off * n
    c.path([tuple(a - 0.16 * n), tuple(b - 0.16 * n), tuple(b + 0.16 * n), tuple(a + 0.16 * n)], closed=True, color=color, fill=tint(color, 0.85), width=0.9)
    for r, s in ((p, a), (q, b)):
        c.segment(tuple(r), tuple(s), color=color, width=0.6, dash="dotted")
    m = (a + b) / 2 + 0.42 * np.sign(off) * n
    words(c, m[0], m[1], text, color=color)


@figure("q2-07-lab-chain-of-clay", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two chains of five balls of clay, joined by toothpicks and numbered 1 to 5. The left chain is a flat zigzag, and a strip of paper named anti, 15.1 cm, reaches from ball 1 to ball 4. In the right chain the first bond is turned, ball 1 has moved out of the plane, and a shorter strip named gauche, 11.5 cm, reaches from ball 1 to ball 4.")
def clays(c):
    page(c, FULL, 2.7)
    one, two = chain("aa"), chain("+a")
    assert (round(K * dist(one[0][1], one[3][1]), 1), round(K * dist(two[0][1], two[3][1]), 1), round(K * dist(one[0][1], one[4][1]), 1)) == (15.1, 11.5, 19.6)
    p = clay(c, one, (3.4, 3.7), 1.12, 0, 0)
    strip(c, p[0], p[3], "anti, 15.1 cm", HYBRID, -1.35)
    q = clay(c, two, (10.2, 3.7), 1.12, 20, -25)
    strip(c, q[0], q[3], "gauche, 11.5 cm", EXACT, -1.35)
    lines(c, 3.4, 0.4, "a a: flat on the table")
    lines(c, 10.2, 0.4, "+ a: the first bond is turned")
