"""P4, Chapter 5, fig:war-root. The fit with a root of T in front, divided by the plain fit, for the five constants of 1921."""

from _p4_05 import LINE, N2O5, WIDE, ZERO, R, frame, math, np, page, pl, text

from chb.figlib import figure

H = 2.5
FIT = pl.linear_fit(N2O5.x, N2O5.y + 0.5 * np.log(N2O5.x))
root = lambda x: FIT(x) - 0.5 * np.log(x)                  # noqa: E731
ratio = lambda t: 100 * (math.exp(root(1 / (t + ZERO)) - N2O5.ln(1 / (t + ZERO))) - 1)                # noqa: E731
assert f"{-FIT.slope * R / 1e3:.1f}" == "102.3" and max(abs(ratio(t)) for t in range(25, 66)) < 0.051
assert 7 < 2 * 100 * N2O5.s < 8.5                          # the scatter, up and down: about forty times 0.2 percent


@figure("p4-05-root-of-t", size=(WIDE, H), kind="graph",
        alt="The difference of the two fitted curves in percent against the temperature from 25 to 65 degrees, on an axis from minus 0.1 to 0.1 percent. The curve is a flat arc that stays within "
            "0.05 percent of zero.")
def root_of_t(c):
    page(c, WIDE, H)
    f = frame(c, (20, 70), (-0.1, 0.1), (1.25, 0.95, 8.8, 5.4))
    f.axes("t", r"\mathrm{difference\ of\ the\ two\ fits}", r"^\circ\mathrm{C}", r"\%", xticks=(20, 30, 40, 50, 60, 70), yticks=(-0.1, -0.05, 0, 0.05, 0.1),
           yticklabels=("$-0.10$", "$-0.05$", "0", "0.05", "0.10"), over=0.25)
    c.segment(f(20, 0), f(70, 0), color="muted", width=0.8, dash="dashed")
    f.curve(ratio, 25, 65, color=LINE, width=1.6)
    text(c, *f(45, 0.075), r"the points scatter by 4\,\%", "muted", size="footnotesize")
    text(c, *f(45, ratio(45)), r"with $\sqrt{T}$, divided by without", LINE, "below" if ratio(45) < 0 else "above", gap=6, size="footnotesize")
