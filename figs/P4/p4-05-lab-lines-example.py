"""P4, Chapter 5, fig:war-lab-lines. The ten invented runs of the home lab, their line with its band, and the slope of 53 kJ/mol."""

from _p4_05 import COLD, GREY, INK, LINE, WARM, WIDE, Line, R, area, frame, kelvin_top, np, page, rings, text

from chb.figlib import figure

H = 3.1
RUNS = ((5, 155, 144), (15, 90, 74), (25, 72, 67), (35, 38, 43), (45, 27, 25))
L = Line([t for t, *v in RUNS for _ in v], [1 / s for _, *v in RUNS for s in v])
assert f"{L.e:.1f} {L.ue:.1f} {L.tm:.1f} {L.s:.2f}" == "30.9 2.0 297.5 0.12"


@figure("p4-05-lab-lines-example", size=(WIDE, H), kind="graph",
        alt="The logarithm of one over the time against 1/T, with ten open rings in five pairs. A line with a thin band runs through them. A steeper dashed line through the same "
            "middle misses the pairs at both ends.")
def lab(c):
    page(c, WIDE, H)
    f = frame(c, (3.1, 3.64), (-5.6, -2.7), (1.05, 0.95, 8.9, 6.2))
    f.axes("1000/T", "", r"\mathrm{K}^{-1}", "", xticks=(3.1, 3.2, 3.3, 3.4, 3.5, 3.6), yticks=(-5.5, -5, -4.5, -4, -3.5, -3), over=0.25)
    kelvin_top(c, f, (45, 35, 25, 15, 5))
    text(c, 0.35, 7.3, r"$\ln(1/\mathrm{time})$", "ink", "right", gap=0)
    x = np.linspace(3.12, 3.62, 40)
    m, u = L.ln(x / 1e3), L.u(x / 1e3)
    area(c, f, [*zip(x, m + u, strict=True), *zip(x[::-1], (m - u)[::-1], strict=True)], LINE, 0.75)
    c.segment(f(x[0], m[0]), f(x[-1], m[-1]), color=LINE, width=1.3)
    y = lambda v: L.ym - 53e3 / R * (v / 1e3 - L.xm)        # noqa: E731
    c.segment(f(3.16, y(3.16)), f(3.55, y(3.55)), color=GREY, width=1.1, dash="dashed")
    rings(c, f, L.x * 1e3, L.y, INK, 2.0)
    text(c, *f(3.24, y(3.24)), "53 kJ/mol", GREY, "right", gap=8, size="footnotesize")
    text(c, *f(3.5, float(L.ln(3.5e-3))), "31 kJ/mol", LINE, "above right", gap=5, size="footnotesize")
    text(c, 1.25, 1.22, "warm", WARM, "right", gap=0, size="footnotesize")
    text(c, 8.8, 1.22, "cold", COLD, "left", gap=0, size="footnotesize")
