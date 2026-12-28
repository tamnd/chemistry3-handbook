"""M2, Chapter 7, fig:rtb-density. The density of states of a chain, lying on its side, with one electron from each atom."""

from _m2_bands import (
    BACK,
    BAND,
    FULL,
    FULLC,
    crowd,
    figure,
    limits,
    np,
    page,
    say,
    tint,
)


@figure("m2-07-density-of-a-chain", size=(FULL, 2.9), kind="graph",
        alt="A curve of the density of states, drawn to the right against the energy upwards. It is small in the middle, grows slowly and shoots to the right at both limits. The "
            "lower half is dark and marked as filled, up to the line at alpha. A mark at 1.9 beta says 3.2 times the middle.")
def density(c):
    page(c, FULL, 2.9)
    x0, y0, s, w = 2.2, 3.95, 1.32, 1.15
    limits(c, x0, 12.9, y0, s)
    e = np.linspace(-1.985, 1.985, 700)
    x = np.minimum(crowd(e) * w, 9.6)
    pts = np.column_stack([x0 + x, y0 + s * e])
    low = pts[e <= 0]
    c.polygon([(x0, pts[0][1]), *low, (x0, y0)], color=None, fill=tint(FULLC, 0.72), layer=BACK)
    c.polygon([(x0, y0), *pts[e >= 0], (x0, pts[-1][1])], color=None, fill=tint(BAND, 0.9), layer=BACK)
    c.path(pts, color=BAND, width=2.0)
    c.path([(x0, 1.0), (x0, 7.1)], color="ink", width=0.9, arrow="->")
    c.path([(x0, 1.0), (12.9, 1.0)], color="ink", width=0.9, arrow="->")
    c.label((x0 - 0.05, 7.1), "E", pos="left", gap=3)
    c.label((12.9, 1.0), "g(E)", pos="below", gap=4)
    y = y0 - 1.9 * s
    c.path([(x0 + crowd(-1.9) * w + 1.9, y + 0.75), (x0 + crowd(-1.9) * w + 0.12, y + 0.06)], color="ink", width=0.8, arrow="->")
    say(c, x0 + crowd(-1.9) * w + 1.95, y + 0.8, "at $\\alpha + 1.9\\beta$: 3.2 times the middle", pos="right")
    say(c, 4.0, y0 + 0.32, "highest filled level, with one electron from each atom", pos="right")
    say(c, 2.32, y0 - 0.75, "filled", pos="right")
    say(c, 2.32, y0 + 1.3, "empty", pos="right")
    c.path([(3.95, y0 + 0.3), (3.5, y0 + 0.05)], color="ink", width=0.8, arrow="->")
