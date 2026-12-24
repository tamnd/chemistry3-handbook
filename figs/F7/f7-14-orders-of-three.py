"""F7, Chapter 14, fig:flx-three. The six exchanges of three things beside the six moves of a triangle."""

from _f7_14 import DASH, MIRROR, TURN, around, page, polar

from chb.figlib import FULL, figure

EXCHANGE = {"E": (1, 2, 3), "(123)": (3, 1, 2), "(132)": (2, 3, 1), "(12)": (2, 1, 3), "(13)": (3, 2, 1), "(23)": (1, 3, 2)}
PLACE = (90, 210, 330)


@figure("f7-14-orders-of-three", size=(FULL, 3.4), kind="drawing",
        alt="Six columns for E, (123), (132), (12), (13) and (23). In the upper row three numbered dots with arrows show where each number goes. In the lower row a triangle has done the move: nothing, a turn by 120 degrees one way or the other way, or a mirror through one corner. The numbers at its corners are those of the exchange.")
def three(c):
    page(c, FULL, 3.4)
    c.text((0.1, 8.25), "each number goes to the place at its arrow", size="small", pos="right", gap=0, color="mutedtext")
    c.text((0.1, 3.95), "the triangle after its move", size="small", pos="right", gap=0, color="mutedtext")
    for i, (name, order) in enumerate(EXCHANGE.items()):
        x = 1.2 + 2.21 * i
        color = TURN if i in (1, 2) else MIRROR if i > 2 else "ink"
        m = (x, 6.35)
        dots = [polar(0.72, a, m) for a in PLACE]
        for place, n in enumerate(order):                                            # n came here
            p, q = dots[n - 1], dots[place]
            if p == q:
                continue
            d = ((q[0] - p[0]) / 1.247, (q[1] - p[1]) / 1.247)
            side = 0.1 if i > 2 else 0
            c.arrow((p[0] + 0.27 * d[0] - side * d[1], p[1] + 0.27 * d[1] + side * d[0]), (q[0] - 0.27 * d[0] - side * d[1], q[1] - 0.27 * d[1] + side * d[0]), color=color, width=1.5)
        for n, p in enumerate(dots, 1):
            c.circle(p, 0.22, fill="white", color="ink", width=0.9)
            c.text(p, str(n), size="small")
        c.text((x, 4.95), name, color=color)
        m = (x, 2.2)
        ends = [polar(0.92, a, m) for a in PLACE]
        c.path(ends, closed=True, color="ink", fill="#EEF2F7", width=1.4)
        for p, a, n in zip(ends, PLACE, order, strict=True):
            c.text(polar(0.5, a, m), str(n), size="small")
        if i in (1, 2):
            around(c, m, 1.0, 100 if i == 1 else 80, 100 if i == 1 else -100)
        if i > 2:
            a = PLACE[5 - i]
            assert order[5 - i] == 6 - i
            for lo, hi in ((1.18, 0.98), (0.27, -0.8)):                              # a gap for the number
                c.segment(polar(lo, a, m), polar(hi, a, m), color=MIRROR, width=1.6, dash=DASH[MIRROR])
        c.label((x, 0.55), ("E", "C_3", "C_3^{-1}", r"\sigma", r"\sigma", r"\sigma")[i], pos="center", color=color)
