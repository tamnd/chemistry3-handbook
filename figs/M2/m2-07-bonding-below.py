"""M2, Chapter 7, fig:rtb-bonding. The lower half of a band binds and the upper half pushes; the gain is largest when the band is half full."""

from _m2_bands import (
    ANTI,
    BACK,
    BOND,
    FULL,
    crowd,
    figure,
    limits,
    math,
    np,
    page,
    pl,
    say,
    tint,
)

GAIN = [4 / math.pi * math.sin(math.pi * n / 2) for n in (0, 0.5, 1, 2)]
assert round(GAIN[2], 3) == 1.273 and round(GAIN[1], 2) == 0.90 and abs(GAIN[3]) < 1e-9


@figure("m2-07-bonding-below", size=(FULL, 3.0), kind="graph",
        alt="Left, the density of states of a chain with its lower half in green, marked binds, and its upper half in red, marked pushes. Right, a hill: the gain of each atom "
            "against the number of electrons from each atom. It is zero at 0 and at 2 electrons and has its top of 1.27 beta at 1 electron.")
def below(c):
    page(c, FULL, 3.0)
    x0, y0, s, w = 2.0, 4.0, 1.3, 0.72
    limits(c, x0, 5.9, y0, s)
    e = np.linspace(-1.98, 1.98, 500)
    pts = np.column_stack([x0 + np.minimum(crowd(e) * w, 3.6), y0 + s * e])
    for part, ink in ((e <= 0, BOND), (e >= 0, ANTI)):
        q = pts[part]
        c.polygon([(x0, q[0][1]), *q, (x0, q[-1][1])], color=None, fill=tint(ink, 0.75), layer=BACK)
        c.path(q, color=ink, width=2.0)
    c.path([(x0, 1.1), (x0, 7.0)], color="ink", width=0.9, arrow="->")
    c.path([(x0, 1.1), (6.0, 1.1)], color="ink", width=0.9, arrow="->")
    c.label((x0 - 0.05, 7.0), "E", pos="left", gap=3)
    c.label((5.8, 1.1), "g(E)", pos="below", gap=4)
    say(c, 3.4, y0 - 1.2, "binds", pos="right", color=BOND)
    say(c, 3.4, y0 + 1.2, "pushes", pos="right", color=ANTI)
    f = pl.Frame(c, (0, 2.1), (0, 1.5), box=(8.0, 1.2, 12.9, 6.3))
    f.axes(x="", y="", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 0.5, 1, 1.5])
    n = np.linspace(0, 2, 120)
    g = 4 / math.pi * np.sin(math.pi * n / 2)
    c.path([f(a, b) for a, b in zip(n[n <= 1], g[n <= 1], strict=True)], color=BOND, width=2.0)
    c.path([f(a, b) for a, b in zip(n[n >= 1], g[n >= 1], strict=True)], color=ANTI, width=2.0)
    c.point(f(1, 4 / math.pi), color="ink", r=2.4)
    c.text(f(1, 4 / math.pi), "1.27", pos="above", gap=5)
    say(c, 10.4, 0.3, "electrons from each atom")
    say(c, 8.15, 6.75, "gain of each atom, in $|\\beta|$", pos="right")
