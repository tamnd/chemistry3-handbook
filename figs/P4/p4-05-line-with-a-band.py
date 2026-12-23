"""P4, Chapter 5, fig:war-line-with-a-band. The uncertainty of the fitted constant, in percent, against the temperature."""

from _p4_05 import INK, LINE, N2O5, READY, WIDE, ZERO, area, dots, frame, np, page, text

from chb.figlib import figure

H = 2.7
u = lambda t: 100 * float(N2O5.u(1 / (t + ZERO)))          # noqa: E731
assert [round(u(t), 1) for t in (0, 44.4)] == [6.6, 1.8]


@figure("p4-05-line-with-a-band", size=(WIDE, H), kind="graph",
        alt="The uncertainty of the line in percent against the temperature from 0 to 100 degrees. The curve is lowest, 1.8 percent, at 44 degrees, inside the range of the "
            "five points from 25 to 65. It climbs to 6.6 percent at 0 degrees and to about 6 at 100.")
def band(c):
    page(c, WIDE, H)
    f = frame(c, (0, 100), (0, 8), (1.0, 0.95, 8.7, 6.0))
    f.axes("t", r"\mathrm{uncertainty\ of\ the\ line}", r"^\circ\mathrm{C}", r"\%", xticks=(0, 20, 40, 60, 80, 100), yticks=(0, 2, 4, 6, 8), over=0.25)
    area(c, f, [(25, 0), (65, 0), (65, 8), (25, 8)], INK, 0.93)
    text(c, *f(45, 7.3), "the five points", "muted", size="footnotesize")
    t = np.linspace(0, 100, 80)
    c.path([f(v, u(v)) for v in t], color=LINE, width=1.4)
    dots(c, f, N2O5.t, [u(v) for v in N2O5.t], INK, 2.0)
    c.circle(f(0, u(0)), 0.1, n=30, color=READY, fill="white", width=1.1)
    text(c, *f(0, u(0)), r"6.6\,\%", READY, "right", gap=8, size="footnotesize")
    text(c, *f(44.4, u(44.4)), r"1.8\,\%", READY, "below", gap=6, size="footnotesize")
