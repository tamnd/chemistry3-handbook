"""O3, Chapter 7, fig:ham-better-fit. The benzyl chlorides at 60 °C on two rulers."""

from _o3_07 import BENZYL, FULL, META, PARA, PLUS, POINT, RATE_NAME, SIGMA_NAME, dot, figure, fit, graph, line, name, page, relative, say

ROWS = relative(BENZYL, 0)


@figure("o3-07-better-fit-is-no-proof", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Two graphs with the same seven rates. On the left against sigma, with the slope minus 2.0 and R squared 0.88. On the right "
            "against sigma plus, with the slope minus 1.8 and R squared 0.93. Para CH3 stands above the line in both, and nearer to it "
            "on the right.")
def better_fit(c):
    page(c, FULL, 2.75)
    for k, (axis, goal) in enumerate(((SIGMA_NAME, 0.88), (r"$\sigma^+$", 0.93))):
        x = 1.35 + 6.5 * k
        f = graph(c, (x, 1.1, x + 5.4, 6.0), (-0.4, 0.8), (-1.3, 1.2), axis, RATE_NAME if k == 0 else "", [-0.4, 0, 0.4, 0.8], [-1, 0, 1], yd=0)
        pts = [(p, g, s if k == 0 else PLUS[g][0 if p == "m" else 1] if g != "H" else 0.0, v) for p, g, s, v in ROWS]
        b, _, a, r2 = fit([(s, v) for *_, s, v in pts])
        assert abs(r2 - goal) < 0.006
        line(c, f, b, a, -0.36, 0.72)
        for p, g, s, v in pts:
            dot(c, f, s, v, name(p, g) if g == "CH3" and p == "p" else "", "right", PARA if p == "p" else META if p else POINT, gap=5)
        say(c, x + 5.2, 5.4, f"$R^2 = {r2:.2f}$", "accent", "left")
