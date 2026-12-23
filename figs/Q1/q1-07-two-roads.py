"""Q1, Chapter 7, fig:gue-two-roads. The errors of the sums of bells and of the sums of sines on logarithmic scales."""

from _q1_07 import FULL, GREY, INK, MINUS, PLUS, SUMS, TRUE, frame, math, page, read, text

from chb.figlib import figure

H = 3.0
SINES = [(int(r["sines"]), float(r["energy"]) - 1.7658212) for r in read("sines")]
HYDROGEN = [(n, float(r["error_hartree"])) for n, r in sorted(SUMS.items())]
NEAR = [(n, e) for n, e in SINES if n in (2, 4, 6, 8, 10)]
assert abs(TRUE[0] - 1.7658212) < 5e-6 and [round(e, 5) for _, e in SINES[:4]] == [0.23418, 0.01066, 0.0086, 0.00199]
_x, _y = [math.log10(n) for n, _ in NEAR], [math.log10(e) for _, e in NEAR]
_mx, _my = sum(_x) / 5, sum(_y) / 5
SLOPE = sum((x - _mx) * (y - _my) for x, y in zip(_x, _y)) / sum((x - _mx) ** 2 for x in _x)
assert -2.6 < SLOPE < -2.4


@figure("q1-07-two-roads", size=(FULL, H), kind="graph",
        alt="Left: errors against the number of functions. The points of the bells fall on a nearly straight line, from 0.08 to 0.00005 for six bells. The points of the sines fall fast to two and then in pairs, more and more "
            "slowly. Right: the sines against the logarithm of the number, nearly straight, beside a dashed line with the slope minus 3.")
def roads(c):
    page(c, FULL, H)
    ticks = dict(yticks=[-4, -3, -2, -1, 0], yticklabels=["0.0001", "0.001", "0.01", "0.1", "1"], over=0.15)
    f = frame(c, (0, 10.5), (-4.4, 0), (1.5, 1.2, 6.7, 6.6))
    f.axes("", r"\mathrm{error}", xticks=[0, 2, 4, 6, 8, 10], **ticks)
    text(c, 4.1, 0.35, "number of functions", INK)
    for pts, col, hollow, dash in ((HYDROGEN, PLUS, False, "solid"), ([p for p in SINES if p[0] <= 10], MINUS, True, "dashed")):
        c.path([f(n, math.log10(e)) for n, e in pts], color=col, width=1.1, dash=dash)
        for n, e in pts:
            c.point(f(n, math.log10(e)), color=col, r=2.5, hollow=hollow)
    text(c, *f(7.3, -2.65), "sines", MINUS, "right", gap=0)
    text(c, *f(3.2, -3.6), "bells", PLUS, "left", gap=2)
    g = frame(c, (0, 1.2), (-4.4, 0), (8.2, 1.2, 12.9, 6.6))
    g.axes("", r"\mathrm{error}", xticks=[0, math.log10(2), math.log10(4), 1], xticklabels=["1", "2", "4", "10"], **ticks)
    text(c, 10.55, 0.35, "number of sines", INK)
    b = math.log10(NEAR[-1][1]) + 3
    c.segment(g(0.55, b - 3 * 0.55 - 0.25), g(1.1, b - 3 * 1.1 - 0.25), color=GREY, width=1.2, dash="dashed")
    for n, e in SINES:
        c.point(g(math.log10(n), math.log10(e)), color=MINUS, r=2.5, hollow=True)
    text(c, *g(0.52, -3.4), "slope $-3$", INK)
