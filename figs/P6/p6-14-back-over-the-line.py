"""P6, Chapter 14, fig:top-back-over. Three ways on the map: one crosses once, one three times, one comes back for good."""

from _p6_14 import ENERGY, FILL, FULL, line, page, tint, WAY, words

from chb.figlib import figure


@figure("p6-14-back-over-the-line", size=(FULL, 3.1), kind="map",
        alt="Three maps of the same pass with a red line. Way 1 crosses once to the right. Way 2 crosses to the right, back to the "
        "left and again to the right. Way 3 crosses and goes back. Under them the crossings: 1 and 0, 2 and 1, 1 and 1.")
def f(c):
    page(c, FULL, 3.1)
    def level(x0, y0, k):
        """One edge of the valley with a narrow place in the middle."""
        return [(x0 + 3.9 * i / 40, y0 + k * (0.42 + 0.075 * (i / 10 - 2) ** 2)) for i in range(41)]

    ways = (((0.2, -0.3), (0.9, 0.2), (1.6, -0.1), (2.2, 0.1), (3.0, -0.2), (3.7, 0.3)),
            ((0.2, 0.3), (1.2, 0.15), (2.3, 0.28), (2.62, 0.05), (2.2, -0.02), (1.6, -0.02), (1.42, -0.15), (1.7, -0.28), (2.4, -0.25), (3.7, -0.3)),
            ((0.2, 0.35), (1.3, 0.2), (2.3, 0.2), (2.65, 0.0), (2.3, -0.18), (1.3, -0.2), (0.2, -0.4)))
    for i, pts in enumerate(ways):
        x0, y0 = 0.3 + 4.45 * i, 4.4
        m = x0 + 1.95
        for k in (1.0, 1.55, 2.1):
            for s in (1, -1):
                c.path(level(x0, y0, s * k), color=tint("#8A6D3B", 0.4), width=0.8, layer=FILL)
        line(c, (m, y0 - 1.0), (m, y0 + 1.0), width=2.0)
        c.path([(x0 + x, y0 + 1.15 * y) for x, y in pts], color=WAY, width=1.9, arrow="->", smooth=True)
        right = sum(a[0] < 1.95 <= b[0] for a, b in zip(pts, pts[1:]))
        left = sum(b[0] < 1.95 <= a[0] for a, b in zip(pts, pts[1:]))
        assert (right, left) == ((1, 0), (2, 1), (1, 1))[i]
        words(c, m, 6.95, f"way {i + 1}")
        words(c, m, 1.55, f"to the right: {right}")
        words(c, m, 1.05, f"to the left: {left}")
        words(c, m, 0.45, f"arrived: {right - left}", color=ENERGY)
