"""Q2, Chapter 11, fig:chg-wide. A wide function of carbon over the density of the free oxygen atom."""

from _q2_11 import BACK, FILL, FULL, HYBRID, LOW, MARK, SMALL, atoms, exp, free, np, page, pl, tint, words

from chb.figlib import figure


@figure("q2-11-wide-function-reaches-over", size=(FULL, 2.2), kind="graph",
        alt="Two hills over a line. A sharp peak stands at the oxygen atom. A wide low hill has its centre at the carbon atom and is still about half as high at the oxygen atom.")
def fig(c):
    page(c, FULL, 2.2)
    o = 100 * next(p for s, p in atoms("methanol") if s == "O")[0]
    f = pl.Frame(c, (-330, 430), (0, 1.08), box=(0.4, 1.35, 13.1, 5.2))
    x = np.linspace(-330, 430, 381)
    wide = np.exp(-0.05 * (x / 52.9177) ** 2)
    own = np.minimum(1.04, free("O", np.abs(x - o) / 100) / free("O", 0.3))
    c.path([f(-330, 0), *[f(u, v) for u, v in zip(x, wide)], f(430, 0)], closed=True, color=None, fill=tint(HYBRID, 0.82), layer=BACK)
    c.path([f(u, v) for u, v in zip(x, wide)], color=HYBRID, width=1.6)
    c.path([f(o - 150, 0), *[f(u, v) for u, v in zip(x, own) if abs(u - o) < 150], f(o + 150, 0)], closed=True, color=None, fill=tint(LOW, 0.6), opacity=0.7, layer=FILL)
    for side in (-1, 1):
        c.path([f(u, v) for u, v in zip(x, own) if 0 < side * (u - o) < 150 and v < 1.04], color=LOW, width=1.6)
    c.segment(f(-330, 0), f(430, 0), width=0.8)
    for u, s in ((0, "C"), (o, "O")):
        c.circle(f(u, 0), 0.09, color=None, fill="ink", layer=MARK)
        words(c, f(u, 0)[0], 0.95, s)
    words(c, f(-120, 0)[0], f(0, 0.86)[1], "function of carbon", pos="left", color=HYBRID)
    words(c, f(o + 45, 0)[0], f(0, 0.86)[1], "cloud of the oxygen atom", pos="right", color=LOW)
    x0, x1 = f(-300, 0)[0], f(-200, 0)[0]
    c.segment((x0, 0.55), (x1, 0.55), width=1.2)
    words(c, x1 + 0.15, 0.55, "100 pm", pos="right", gap=0, size=SMALL)
    assert abs(exp(-0.05 * (o / 52.9177) ** 2) - 0.7) < 0.03
