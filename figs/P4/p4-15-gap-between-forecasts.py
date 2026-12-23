"""P4, Chapter 15, fig:clo-gap-graph. The two forecasts of the wait against the peroxide, with bands for a scatter of 10 percent."""

from _p4_15 import FILL, FULL, NEW, OLD, frame, lines, math, np, page, tint, wait_new

from chb.figlib import figure


@figure("p4-15-gap-between-forecasts",
        size=(FULL, 2.7),
        aspect="auto",
        kind="graph",
        alt="A graph with logarithmic axes: the wait, as a multiple of the wait with 3.0 millilitres of peroxide, against the "
        "peroxide from 0.3 to 3 millilitres. The story of 2019 is a flat band at 1. The story of 2025 is a band that climbs to "
        "the left: 2.0 at 1.5 millilitres, 5.2 at 0.6 and 10.9 at 0.3.")
def gap_between_forecasts(c):
    page(c, FULL, 2.7)
    lg = math.log10
    f = frame(c, (lg(0.25), lg(3.6)), (lg(0.7), lg(15)), (1.5, 1.2, 10.0, 6.0))
    xt, yt = (0.3, 0.6, 1.5, 3.0), (1, 2, 5, 10)
    f.axes(
        "\\text{peroxide}",
        "\\text{wait}",
        "",
        "",
        xticks=[lg(v) for v in xt],
        yticks=[lg(v) for v in yt],
        xticklabels=[f"{v:.1f}" for v in xt],
        yticklabels=[str(v) for v in yt],
    )
    xs = np.linspace(lg(0.28), lg(3.3), 60)
    for fn, col in ((lambda v: 1.0, OLD), (lambda v: wait_new(v) / wait_new(3.0), NEW)):
        up, down = ([lg(k * fn(10**x)) for x in xs] for k in (1.1, 1 / 1.1))
        c.path([*f.pts(xs, up), *f.pts(xs, down)[::-1]], closed=True, color=None, fill=tint(col, 0.75), layer=FILL)
        f.curve(lambda x, fn=fn: lg(fn(10**x)), lg(0.28), lg(3.3), color=col, width=1.6)
    for v in xt[:3]:
        r = wait_new(v) / wait_new(3.0)
        c.path([f(lg(v), lg(1.13)), f(lg(v), lg(r / 1.13))], color="ink", width=0.9, arrow="<->")
        c.text(f(lg(v), lg(r)) + (0.1, 0.32), f"{r:.1f}", pos="right", gap=2, color=NEW)
    c.text((5.75, 0.25), "mL in 15 mL, logarithmic", pos="center", color="muted")
    lines(c, 10.6, 5.2, "2025: it grows", color=NEW)
    lines(c, 10.6, 2.0, "2019: it stays", color=OLD)
    lines(c, 10.6, 4.3, "bands: scatter", "of 10 percent", color="muted", step=0.5)
    lines(c, 10.6, 3.05, "1 = with 3.0 mL", color="muted")
