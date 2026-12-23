"""Q1, Chapter 11, fig:pic-error-one-right. The idea of a judge over two books, crossed out, beside two roads to one town."""

from _q1_11 import FIRST, INK, KINETIC, MIXED, NARROW, SECOND, cross, figure, np, page, row, text, tint

H = 2.9
A, B, M = (row("lowest", "function", n + ", best size")["depth_eV"] for n in ("orbitals", "atoms", "mixed"))
assert (round(float(A), 2), round(float(B), 2), round(float(M), 2)) == (3.49, 3.78, 4.03)


def book(c, x, y, col, turn=0.0):
    u, v = np.array([np.cos(turn), np.sin(turn)]), np.array([-np.sin(turn), np.cos(turn)])
    at = np.array([x, y])
    c.path([at - 0.55 * u - 0.7 * v, at + 0.55 * u - 0.7 * v, at + 0.55 * u + 0.7 * v, at - 0.55 * u + 0.7 * v], closed=True, color=col, width=1.0, fill=tint(col, 0.8))
    c.segment(at - 0.38 * u - 0.7 * v, at - 0.38 * u + 0.7 * v, color=col, width=0.8)
    for d in (0.3, 0.05):
        c.segment(at - 0.2 * u + d * v, at + 0.38 * u + d * v, color=col, width=1.4)


@figure("q1-11-error-one-picture-is-right", size=(NARROW, H), kind="drawing",
        alt="Left, crossed out in red: the hammer of a judge between two books, one of which falls over. Right: two roads that come from the upper left and the lower left and meet at one small town. On each road is a stop: one orbital for both, 3.49 electronvolts, and one electron at each atom, 3.78. The town has 4.03.")
def judge(c):
    page(c, NARROW, H)
    y = 4.2
    book(c, 1.15, y, SECOND, 0.0)
    book(c, 4.55, y - 0.25, FIRST, -0.9)
    at, u, v = np.array([2.75, y + 0.75]), np.array([0.94, 0.34]), np.array([-0.34, 0.94])
    c.path([at - 0.45 * u - 0.25 * v, at + 0.45 * u - 0.25 * v, at + 0.45 * u + 0.25 * v, at - 0.45 * u + 0.25 * v], closed=True, color=INK, width=1.0, fill="#C8A27A")
    c.path([at - 0.25 * v, at - 1.6 * v], color="#8B5E34", width=3.2)
    c.path([(2.35, 2.75), (3.75, 2.75), (3.75, 2.95), (2.35, 2.95)], closed=True, color=INK, width=0.8, fill="#C8A27A")
    cross(c, 0.4, 2.4, 5.4, 5.9)
    text(c, 2.9, 1.3, "one of them must go", KINETIC, size="small", gap=0)
    town = np.array([11.1, 4.1])
    for col, start, bend, words, depth, up in ((FIRST, (6.5, 6.4), (9.3, 6.2), "one orbital for both", A, 1), (SECOND, (6.5, 1.8), (9.3, 2.0), "one electron at each atom", B, -1)):
        t = np.linspace(0, 1, 40)[:, None]
        p = (1 - t) ** 2 * np.array(start) + 2 * t * (1 - t) * np.array(bend) + t**2 * (town - np.array([0.65, 0]))
        c.path(p, color="#D1D5DB", width=9)
        c.path(p, color="white", width=0.9, dash="dashed")
        q = p[16]
        c.circle(tuple(q), 0.17, n=30, color=col, width=1.4, fill="white")
        text(c, 6.45, start[1] + (0.62 if up > 0 else -0.62), f"{words}: {float(depth):.2f} eV", col, "right", gap=0)
    for dx, dy, w, h in ((-0.55, -0.35, 0.5, 0.45), (0.0, -0.35, 0.45, 0.7), (0.5, -0.35, 0.5, 0.5)):
        a, b = town[0] + dx, town[1] + dy
        c.path([(a, b), (a + w, b), (a + w, b + h), (a, b + h)], closed=True, color=INK, width=0.8, fill="#F3F4F6")
        c.path([(a - 0.06, b + h), (a + w + 0.06, b + h), (a + w / 2, b + h + 0.3)], closed=True, color=INK, width=0.8, fill=tint(MIXED, 0.4))
    text(c, town[0] + 0.2, town[1] - 0.75, "one function:", MIXED, gap=0, size="small")
    text(c, town[0] + 0.2, town[1] - 1.2, f"{float(M):.2f} eV", MIXED, gap=0, size="small")
