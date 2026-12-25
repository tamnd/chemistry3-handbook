"""P5, Chapter 8, fig:fcp-lab-clouds. The old cloud and six states of the upper valley on squares, for the lab."""

from _p5_08 import BACK, FULL, GREY, MINUS, PLUS, Frame, W, figure, np, page, say, signed, spring

H = 3.6
Q = 0.243                       # cm, one square: half of sigma


@figure("p5-08-lab-two-curves", size=(FULL, H), kind="drawing",
        alt="Seven curves on squares. On top the old cloud, one hill of eight squares height. Below it six states of the upper valley, each with a dashed line in the middle: state 0 has one hill, state 1 has two, and so on to state 5 with six. The hills are teal with a plus and orange with a minus in turn.")
def draw(c):
    page(c, FULL, H)
    x = np.linspace(-6.4, 6.4, 1200)
    tops = (9, 6, 6, 6)
    y = 9.05
    for r, high in enumerate(tops):
        y -= 0.33 + high * Q
        for j in range(2):
            v = 2 * (r - 1) + j if r else -1
            if r == 0 and j == 1:
                continue
            left = 0.12 + 6.72 * j
            middle = left + 13 * Q
            for k in range(27):
                c.segment((left + k * Q, y), (left + k * Q, y + high * Q), color="light", width=0.5, layer=BACK)
            for k in range(high + 1):
                c.segment((left, y + k * Q), (left + 26 * Q, y + k * Q), color="light", width=0.5, layer=BACK)
            f = Frame(c, (-6.5, 6.5), (0, high), (left, y, left + 26 * Q, y + high * Q))
            u = spring(max(v, 0), x)
            u = u if u[-1] >= 0 else -u
            signed(c, f, x, u, 20 * u * u, 0.7, 1.0)
            c.segment((left, y), (left + 26 * Q, y), width=1.0)
            c.segment((middle, y - 0.06), (middle, y + high * Q), color="ink", width=0.8, dash="dashed")
            say(c, left, y + high * Q + 0.16, "the old cloud: trace this one" if v < 0 else f"state {v}", color="ink", size="footnotesize")
            cuts = np.nonzero(np.diff(np.sign(np.where(np.abs(u) < 1e-9, 0, u))))[0]
            edge = [0, *cuts, len(x) - 1]
            for a, b in zip(edge[:-1], edge[1:], strict=True):
                part = np.abs(u[a:b])
                if b - a > 3 and part.max() > 0.05:
                    m = a + int(part.argmax())
                    say(c, *(f(x[m], 0) + (0 if v % 2 or m < 590 or m > 610 else 0.12, 0.2)), "$+$" if u[m] > 0 else "$-$", pos="center", color=PLUS if u[m] > 0 else MINUS, size="footnotesize")
    say(c, 7.1, 8.35, "One square is half as wide as $\\sigma$.")
    say(c, 7.1, 7.9, "Each cloud covers 40 squares.")
    say(c, 7.1, 7.45, "Teal is plus, orange is minus.")
    say(c, 7.1, 7.0, "computed for two equal springs", color="mutedtext")
