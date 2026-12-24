"""O2, Chapter 14, fig:ser-yield. The share of good chains after n steps, y to the power n."""

from _o2_14 import CENTRE, IN, NOTE, OUT, axes, np, page, words

from chb.figlib import FULL, figure

H = 2.9
X0, Y0, X1, Y1 = 1.55, 1.15, 11.35, 6.75
ROWS = ((0.995, "99.5 %", CENTRE, "78 %"), (0.99, "99 %", IN, "61 %"), (0.95, "95 %", NOTE, "8 %"), (0.90, "90 %", OUT, "0.5 %"))


@figure("o2-14-yield-to-the-power", size=(FULL, H), aspect="auto", kind="graph",
        alt="A graph with the number of steps from 0 to 100 on the lower axis and the share of good chains from 0 to 100 percent on the left axis. Four curves fall from 100 percent. "
            "With 99.5 percent for each step 78 percent are left after 50 steps, with 99 percent 61, with 95 percent 8, and with 90 percent half a percent.")
def power(c):
    page(c, FULL, H)

    def at(n, share):
        return X0 + (X1 - X0) * n / 100, Y0 + (Y1 - 0.35 - Y0) * share

    for s in (0.25, 0.5, 0.75, 1.0):
        c.path([at(0, s), at(100, s)], color="light", width=0.6)
    c.path([at(50, 0), at(50, 1)], color="muted", width=0.8, dash="dashed")
    axes(c, X0, Y0, X1 + 0.35, Y1 + 0.15)
    for s in (0, 25, 50, 75, 100):
        words(c, X0 - 0.15, at(0, s / 100)[1], f"{s} %", pos="left")
    for n in (0, 25, 50, 75, 100):
        c.path([at(n, 0), (at(n, 0)[0], Y0 - 0.1)], color="ink", width=0.9)
        words(c, at(n, 0)[0], Y0 - 0.37, str(n))
    words(c, (X0 + X1) / 2, 0.28, "number of steps")
    words(c, X0 + 0.2, Y1 + 0.2, "share of good chains", pos="right")
    n = np.linspace(0, 100, 200)
    for y, name, ink, left in ROWS:
        c.path(np.array([at(a, y ** a) for a in n]), color=ink, width=1.7)
        v = y ** 50
        assert abs(float(left[:-2]) - 100 * v) < (0.05 if v < 0.01 else 0.5)
        c.circle(at(50, v), 0.09, n=30, color=ink, fill=ink)
        if v > 0.02:
            words(c, at(50, v)[0] + 0.18, at(50, v)[1] + 0.27, left, ink, "right")
        else:
            words(c, at(50, v)[0] - 0.12, at(50, v)[1] + 0.24, left, ink, "left")
        end = {0.995: y ** 100, 0.99: y ** 100, 0.95: 0.115, 0.90: 0.035}[y]
        words(c, X1 + 0.15, at(100, end)[1], name, ink, "right")
    words(c, X1 + 0.15, 4.85, "each step")
