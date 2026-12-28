"""P5, Chapter 13, fig:sky-m82. Ten measured lines of carbon monoxide of the galaxy M82 (Panuzzo and others 2010, table 1)."""

from _p5_13 import BITE, COOL, FULL, LEVEL, WARM, Frame, base, figure, math, page, say, says, side

H = 3.1
LINES = [(4, 461.041, 11.32, 0.33), (5, 576.268, 15.53, 0.45), (6, 691.473, 17.04, 0.46), (7, 806.652, 20.89, 0.84), (8, 921.800, 18.64, 0.65), (9, 1036.912, 17.44, 0.79),
         (10, 1151.985, 12.51, 0.50), (11, 1267.014, 9.28, 0.63), (12, 1381.995, 6.44, 0.57), (13, 1496.922, 3.53, 0.93)]  # J, GHz, 1e-16 W/m², its error

UP = {j: LEVEL[3] + sum(0.0479924307 * nu for k, nu, _, _ in LINES if k <= j) for j, *_ in LINES}  # the height of each level, K; h/k = 0.04799 K per GHz


def fit(points):
    n = len(points)
    mx, my = sum(p[0] for p in points) / n, sum(p[1] for p in points) / n
    slope = sum((x - mx) * (y - my) for x, y in points) / sum((x - mx) ** 2 for x, y in points)
    return slope, my - slope * mx


@figure("p5-13-data-ladder-of-a-galaxy", size=(FULL, H), kind="graph",
        alt="Ten points with bars that fall to the right on a bent path, from the level of J 4 at 55 kelvin to that of J 13 at 503 kelvin. A steep line for 46 kelvin goes through the first four points, a less steep one for 75 kelvin through the last five. No single line meets all ten.")
def draw(c):
    page(c, FULL, H)
    y = lambda j, nu, flux: math.log(flux / (nu / 461.041) ** 4 / j * 4 / 11.32)  # noqa: E731
    pts = [(UP[j], y(j, nu, w)) for j, nu, w, _ in LINES]
    f = Frame(c, (0, 540), (-8.2, 1), (1.3, 0.95, 12.8, 6.7))
    for part, T, colour, dash, a, b in ((pts[:4], 46, BITE, "dashed", 20, 350), (pts[-5:], 75, WARM, "dash dot", 110, 535)):
        m, q = fit(part)
        assert abs(-1 / m - T) < 1, -1 / m
        c.segment(f(a, m * a + q), f(b, m * b + q), color=colour, width=1.2, dash=dash)
    for (e, v), (j, nu, w, d) in zip(pts, LINES, strict=True):
        c.segment(f(e, y(j, nu, w - d)), f(e, y(j, nu, w + d)), color=COOL, width=1.2)
        c.circle(f(e, v), 0.085, color=COOL, width=0.8, fill=COOL)
        if j in (4, 7, 10, 13):
            say(c, *(f(e, v) + (0.14, 0.2)), f"$J={j}$", size="footnotesize", color=COOL)
    say(c, *(f(300, -7.2)), "46 K", color=BITE, pos="left")
    say(c, *(f(148, -3.6)), "75 K", color=WARM, pos="left")
    base(c, f, "height of the level, K", range(0, 501, 100))
    side(c, f, "", (-8, -6, -4, -2, 0))
    c.text((0.2, 7.4), r"$\ln(F_J/\nu_J^4J)$, first point at 0", pos="right", size="small", gap=0)
    says(c, 13.2, 7.4, "measured with the space telescope Herschel")
