"""P8, Chapter 8: two tails in water apart and together, with the water beside them counted."""

from _p8_08 import EDGE, FULL, TAIL, WATER, figure, math, page, panel, polar, tint, words

STEP = 0.5                                    # the grid of the water in centimetres
W, H = 6.2, 4.9


def tails(together):
    """The two tails as upright bars: (x, y0, y1)."""
    return [(2.85, 1.15, 3.75), (3.35, 1.15, 3.75)] if together else [(1.35, 1.15, 3.75), (4.85, 1.15, 3.75)]


def waters(together):
    """Places of the water on a grid, each with a yes for those that stand beside a tail."""
    bars, out = tails(together), []
    for i in range(int(W / STEP)):
        for j in range(int(H / STEP)):
            x, y = 0.35 + STEP * i, 0.3 + STEP * j
            far = min(math.hypot(x - a, max(y0 - y, 0, y - y1)) for a, y0, y1 in bars)
            if far > 0.3:
                out.append((x, y, far < 0.6))
    return out


APART, NEAR = (sum(w[2] for w in waters(t)) for t in (False, True))


@figure("p8-08-water-gets-its-freedom", size=(FULL, 3.0), kind="particles",
        alt=f"Two fields of water molecules on a flat grid. Left, two yellow tails stand apart, and {APART} dark molecules of water stand "
            f"beside them. Right, the tails lie side by side, and only {NEAR} dark molecules stand beside them. The other molecules are pale.")
def freedom(c):
    page(c, FULL, 3.0)
    for k, together in enumerate((False, True)):
        x0 = 0.15 + 6.85 * k
        panel(c, x0, 1.1, x0 + 6.3, 6.1, share=0.97, colour=WATER)
        for n, (x, y, beside) in enumerate(waters(together)):
            p = (x0 + x, 1.1 + y)
            turn = 90 * (n % 2) + 40 if beside else (n * 137) % 360
            ink = EDGE if beside else tint(WATER, 0.45)
            for a in (turn - 52, turn + 52):
                c.circle(polar(p, a, 0.13), 0.065, fill=ink, color=ink, width=0.3)
            c.circle(p, 0.115, fill=ink, color="white", width=0.4)
        for x, y0, y1 in tails(together):
            n = 11
            c.path([(x0 + x + (0.085 if i % 2 else -0.085), 1.1 + y0 + (y1 - y0) * i / n) for i in range(n + 1)], color=TAIL, width=4.0)
        words(c, x0 + 3.15, 6.6, ("two tails apart", "side by side")[k])
        words(c, x0 + 3.15, 0.6, [f"{APART} waters beside a tail", f"{NEAR} waters beside a tail"][k], colour=EDGE)
    c.arrow((6.5, 3.6), (6.95, 3.6), color="ink", width=1.4)
