"""P5, Chapter 12, fig:ftr-windows. A hard and a soft end for the same thin line."""

from _p5_10 import FULL, GREY, INK, TOOL, Graph, figure, np, page, say, says

H, WAY = 3.3, 2.0
D = np.linspace(0, WAY, 4001)
U = np.linspace(-2.5, 2.5, 501)
LINE = 0.02                       # the full width of the line, much less than the window, 1/cm


def back(weight):
    y = np.exp(-np.pi * LINE * D) * weight
    step = D[1]
    w = np.full(len(D), step)
    w[0] = w[-1] = step / 2
    return np.array([2 * float(np.sum(w * y * np.cos(2 * np.pi * u * D))) for u in U])


HARD, SOFT = back(np.ones(len(D))), back(0.5 + 0.5 * np.cos(np.pi * D / WAY))


def width(y):
    inside = U[y >= y.max() / 2]
    return inside[-1] - inside[0]


@figure("p5-12-windows", size=(FULL, H), kind="graph",
        alt="Two columns. Left, a factor that is 1 up to 2 centimetres and then falls to 0 at once, and below it a narrow line with waves on both sides that go below zero. Right, a factor that fades from 1 to 0 like a hill, and below it a wider line with flat feet.")
def draw(c):
    page(c, FULL, H)
    assert abs(width(HARD) - 0.30) < 0.02 and abs(width(SOFT) - 0.50) < 0.02
    most = HARD.max()
    for x0, y, ink, words, soft in ((1.0, HARD, INK, "a hard end", False), (7.6, SOFT, TOOL, "a soft end", True)):
        a = Graph(c, (x0, 5.7, x0 + 5.4, 7.1), (0, 2.5), (0, 1.15))
        p = [(float(d), 0.5 + 0.5 * float(np.cos(np.pi * d / WAY)) if soft else 1.0) for d in D[::100]]
        p += [(WAY, 0.0), (2.5, 0.0)]
        a.area(p, ink, 0.82)
        a.line(p, ink, 1.5)
        a.frame([(0, "0"), (1, "1")] if not soft else (), (0, 1, 2), grid=False)
        say(c, x0 + 0.1, 7.75, words, pos="right", color=ink)
        b = Graph(c, (x0, 1.1, x0 + 5.4, 4.6), (-2.5, 2.5), (-0.28, 1.05))
        c.segment((x0, b.y(0)), (x0 + 5.4, b.y(0)), color=GREY, width=0.6)
        b.line([(float(u), float(v)) for u, v in zip(U, y / most, strict=True)], ink, 1.7)
        b.frame((), [(v, str(v).replace("-", "−")) for v in (-2, -1, 0, 1, 2)], grid=False)
        say(c, x0 + 3.35, 3.9, f"width {width(y):.1f} cm⁻¹", pos="right", color=ink)
    say(c, x0 + 5.4, 5.05, "way, cm", pos="left", color=GREY)
    b.names("distance from the line, cm⁻¹")
    say(c, 1.4, 1.35, "ears, below zero", pos="right")
    says(c, 5.2, 0.32, "calculated")
