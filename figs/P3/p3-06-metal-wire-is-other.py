"""P3, Chapter 6, fig:gib-metal-wire-is-other. Joule's rubber under six pulls, with a steel wire beside it."""

from _p3_06 import GREY, MATTER, dot, page, ph, say, table

from chb.figlib import FULL, figure

H = 3.2
D = table("joule-rubber-1859/extract/lengths.csv")
ROWS = {p: [(t, x) for q, t, x in zip(D["pull_lb"], D["t_mean_C"], D["length_mean_in"], strict=True) if q == p] for p in (7, 14, 21, 28, 35, 42)}


def fit(pts):
    """The straight line of least squares: slope and value at zero."""
    n = len(pts)
    mt, mx = sum(t for t, _ in pts) / n, sum(x for _, x in pts) / n
    b = sum((t - mt) * (x - mx) for t, x in pts) / sum((t - mt) ** 2 for t, _ in pts)
    return b, mx - b * mt


assert [round(1000 * fit(v)[0], 1) for v in ROWS.values()] == [-1.3, -1.7, -2.6, -6.5, -11.0, -13.9]
STEEL = lambda t: 6.95 * (1 + 12e-6 * t)
assert round(STEEL(50) / STEEL(0) - 1, 4) == 0.0006


@figure("p3-06-metal-wire-is-other", size=(FULL, H), kind="graph",
        alt="The length in inches against the temperature from 0 to 50 degrees Celsius for six pulls from 7 to 42 pounds. Every line falls. The line for 42 pounds falls from 8.7 to 8.0, the line for 7 pounds from 4.53 to 4.47. "
            "A grey line for a steel wire looks level.")
def six(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 52), (4, 9), box=(1.0, 0.85, 10.6, 7.3))
    f.axes("t", r"\mathrm{length}", r"^\circ\mathrm{C}", r"\mathrm{inches}", xticks=(0, 10, 20, 30, 40, 50), yticks=(4, 5, 6, 7, 8, 9), over=0.25, grid=False)
    for p, pts in ROWS.items():
        b, a = fit(pts)
        f.curve(lambda t, a=a, b=b: a + b * t, 0, 51, color=MATTER)
        for t, x in pts:
            dot(c, f(t, x), MATTER, 0.09)
        say(c, *f(52, a + 51 * b), f"{p} pounds", MATTER, "right", gap=3)
    f.curve(STEEL, 0, 32, color=GREY, dash="dashed")
    say(c, *f(3, 6.95), "a steel wire", GREY, "below right", gap=2)
