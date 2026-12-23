"""P3, Chapter 7, fig:pot-gases-in-a-mixture. Air and pure oxygen on two sides of a wall that only oxygen can cross."""

from _p3 import page
from _p3_07 import GIBBS, MATTER, lines, log_mu, words

from chb.figlib import FULL, MARK, figure
from chb.figlib import particles as pt

COLOURS = "real"
O2, N2 = 4, 15                                                # 21 percent of the molecules
assert round(O2 / (O2 + N2), 2) == 0.21
MU = log_mu(0.21)
assert round(MU, 2) == -3.87


@figure("p3-07-gases-in-a-mixture", size=(FULL, 2.8), kind="particles",
        alt="Two chambers of equal size with a wall that only oxygen can cross. On the left 15 nitrogen and 4 oxygen molecules, "
            "on the right 4 oxygen molecules. The oxygen has 0.21 bar on both sides, the total pressures are 1.00 and 0.21 bar, "
            "and the chemical potential of oxygen is 3.87 kJ/mol under its start on both sides.")
def wall(c):
    page(c, FULL, 2.8)
    y0, y1, m, x0, x1 = 2.45, 6.6, 6.73, 1.0, 12.46
    c.rounded_rect(x0, y0, x1, y1, 0.08, width=1.5, fill="#F7F9FB")
    n = 9                                                      # the wall with narrow doors
    for k in range(n):
        a = y0 + (y1 - y0) * k / n
        c.segment((m, a + 0.09), (m, a + (y1 - y0) / n - 0.09), color="ink", width=2.6)
    r = 0.2
    parts = ((x0, m, ["O2"] * O2 + ["N2"] * N2, 5), (m, x1, ["O2"] * O2, 8))
    for lo, hi, what, seed in parts:
        bodies = [[(r, -0.7 * r, 0.0), (r, 0.7 * r, 0.0)] for _ in what]
        room = (lo + 0.2, y0 + 0.15, hi - (0.35 if lo < 2 else 0.1), y1 - 0.15)
        for s, p in zip(what, pt.scatter(bodies, room, seed=seed, gap=0.15), strict=True):
            pt.molecule(c, (p[0], p[1]), s, r=r, turn=p[2])
    c.arrow((m - 0.55, 4.75), (m + 0.6, 4.75), color=MATTER, width=1.8, layer=MARK)
    c.arrow((m + 0.6, 4.4), (m - 0.55, 4.4), color=MATTER, width=1.8, layer=MARK)
    words(c, ((x0 + m) / 2, 6.95), "air")
    words(c, ((m + x1) / 2, 6.95), "pure oxygen")
    for x, total in (((x0 + m) / 2, "1.00"), ((m + x1) / 2, "0.21")):
        lines(c, (x, 1.95), [f"total pressure {total} bar"])
        lines(c, (x, 1.45), ["oxygen 0.21 bar"], color=MATTER)
        c.text((x, 0.9), f"$\\mu_\\mathrm{{O}} - \\mu_\\mathrm{{O}}^\\circ = {MU:.2f}$ kJ/mol", color=GIBBS)
    pt.key(c, (4.4, 0.3), ["O2", "N2"], r=0.15, step=2.6, words={"O2": "oxygen", "N2": "nitrogen"})
