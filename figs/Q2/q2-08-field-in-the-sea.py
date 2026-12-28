"""Q2, Chapter 8, fig:sur-field-in-the-sea. The field of an ion in empty space and in a smooth body, and where the gain is collected."""
from _q2_08 import FULL, HYBRID, MINUS, SEA, STRUT, figure, frame, lines, math, np, page, tint


@figure("q2-08-field-in-the-sea", size=(FULL, 3.0), kind="graph",
        alt="Left, two ions of the same size. The one in empty space has twenty field lines. The one in a blue body has twenty lines that stop at its wall, and only four that go on. Right, the share of the gain that is collected up to a distance: nothing at 181 pm, one half at 362 pm, three quarters at 724 pm and 91 percent at 2000 pm.")
def chart(c):
    page(c, FULL, 3.0)
    for x, blue in ((1.75, False), (5.1, True)):
        p, r = (x, 4.0), 0.42
        if blue:
            c.circle(p, 1.6, color=None, fill=tint(SEA, 0.75))
        for k in range(20):
            a = 2 * math.pi * k / 20 + 0.08
            far = 1.55 if not blue or k % 5 == 0 else 0.0
            if far:
                u = (math.cos(a), math.sin(a))
                c.segment((p[0] + r * u[0], p[1] + r * u[1]), (p[0] + far * u[0], p[1] + far * u[1]), color=MINUS, width=0.9)
        c.circle(p, r, color=MINUS, fill=tint(MINUS, 0.6), width=1.1)
        c.segment((x - 0.12, 4.0), (x + 0.12, 4.0), color="ink", width=1.3)
    lines(c, 1.75, 1.75, "empty space", "20 lines", step=0.48)
    lines(c, 5.1, 1.75, r"$\varepsilon_\mathrm{r} = 5$", "4 lines", step=0.48, color=HYBRID)
    f = frame(c, (0, 2000), (0, 100), (8.1, 1.35, 13.1, 6.5))
    c.polygon([f(181, 0), f(362, 0), f(362, 100), f(181, 100)], color=None, fill=tint(SEA, 0.8))
    f.axes("", "", xticks=(0, 500, 1000, 1500, 2000), yticks=(0, 25, 50, 75, 100), over=0)
    xs = np.linspace(181, 2000, 200)
    c.path(f.pts(xs, 100 * (1 - 181 / xs)), color=HYBRID, width=2.0)
    for x, w in ((362, "50 at 362 pm"), (724, "75 at 724 pm")):
        c.point(f(x, 100 * (1 - 181 / x)), color=HYBRID, r=2.4)
        c.text(f(x + 60, 100 * (1 - 181 / x) - 6), STRUT + w, pos="right", gap=0, size="footnotesize")
    lines(c, 10.6, 0.45, "distance from the middle, pm")
    lines(c, 7.4, 7.05, "share of the gain, percent", pos="right", size="footnotesize", color="muted")
