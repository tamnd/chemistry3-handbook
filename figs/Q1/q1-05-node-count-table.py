"""Q1, Chapter 5, fig:hat-node-count-table. The round nodes and the nodes through the nucleus of the first six states, as small signs."""

from _q1_05 import GREY, INK, MOST, POTENTIAL, SQUARE, math, np, page, text

from chb.figlib import FILL, figure

H = 3.2
TURN = np.linspace(0, 2 * math.pi, 73)


@figure("q1-05-node-count-table", size=(MOST, H), kind="drawing",
        alt="A table of signs. Row n equals 1: 1s without a node. Row 2: 2s with one ring, 2p with one line. Row 3: 3s with two rings, 3p with one ring and one line, 3d with two crossed lines. At the right the totals 0, 1 and 2.")
def table(c):
    page(c, MOST, H)
    for l, name in enumerate(("s, $\\ell = 0$", "p, $\\ell = 1$", "d, $\\ell = 2$")):
        text(c, 2.5 + 2.6 * l, 7.6, name, INK, size="small")
    text(c, 10.6, 7.6, "nodes", INK, size="small")
    for n in (1, 2, 3):
        y = 6.2 - 2.25 * (n - 1)
        text(c, 0.75, y, f"$n = {n}$", INK, size="small")
        for l in range(n):
            x = 2.5 + 2.6 * l
            c.circle((x, y), 0.92, n=72, color=GREY, width=0.6)
            balls = n - l - 1
            assert balls + l == n - 1
            for r in {0: (), 1: (0.5,), 2: (0.34, 0.66)}[balls]:
                a, b = r - 0.05, r + 0.05
                c.path([(x + b * math.cos(t), y + b * math.sin(t)) for t in TURN] + [(x + a * math.cos(t), y + a * math.sin(t)) for t in TURN[::-1]], closed=True, color=None, fill=SQUARE, layer=FILL)
            for a in {0: (), 1: (0,), 2: (45, 135)}[l]:
                u = 1.12 * math.cos(math.radians(a)), 1.12 * math.sin(math.radians(a))
                c.segment((x - u[0], y - u[1]), (x + u[0], y + u[1]), color=POTENTIAL, width=2.0)
            c.point((x, y), color=INK, r=1.8)
            text(c, x + 0.78, y - 0.92, f"{n}{'spd'[l]}", INK, "right", gap=0)
        text(c, 10.6, y, str(n - 1), INK, size="normalsize")
