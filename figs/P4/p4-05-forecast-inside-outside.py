"""P4, Chapter 5, fig:war-forecast. Measured constants divided by the line, with the band of the line from -10 to 100 °C."""

from _p4_05 import FULL, INK, LINE, N2O5, READY, SOLID, ZERO, area, dots, frame, math, np, page, text

from chb.figlib import figure

H = 2.8
line = lambda t: math.exp(N2O5.ln(1 / (t + ZERO)))                                    # noqa: E731
RATIO = SOLID / line(0)
assert f"{RATIO:.2f}" == "1.05" and f"{100 * float(N2O5.u(1 / 373.15)):.0f}" == "6"


@figure("p4-05-forecast-inside-outside", size=(FULL, H), kind="graph",
        alt="The ratio of measured to fitted constant against the temperature from minus 10 to 100 degrees. The band around 1 is narrow between 25 and 65 degrees and opens to both "
            "sides. The five points scatter by some percent. At 0 degrees an open ring for the solid stands at 1.05, inside the band.")
def forecast(c):
    page(c, FULL, H)
    f = frame(c, (-10, 100), (0.84, 1.16), (1.4, 0.95, 11.6, 6.2))
    f.axes("t", r"\mathrm{measured\,/\,line}", r"^\circ\mathrm{C}", "", xticks=(0, 20, 40, 60, 80, 100), yticks=(0.85, 0.9, 0.95, 1, 1.05, 1.1, 1.15),
           yticklabels=("0.85", "0.90", "0.95", "1.00", "1.05", "1.10", "1.15"), over=0.25)
    area(c, f, [(25, 0.84), (65, 0.84), (65, 1.16), (25, 1.16)], INK, 0.94)
    t = np.linspace(-10, 100, 90)
    u = N2O5.u(1 / (t + ZERO))
    area(c, f, [*zip(t, np.exp(u), strict=True), *zip(t[::-1], np.exp(-u)[::-1], strict=True)], LINE, 0.75)
    c.segment(f(-10, 1), f(100, 1), color=LINE, width=1.3)
    dots(c, f, N2O5.t, N2O5.k / np.array([line(v) for v in N2O5.t]), INK, 2.1)
    c.circle(f(0, RATIO), 0.12, n=30, color=READY, fill="white", width=1.3)
    text(c, *f(-9, 1.1), "the solid, 1921", READY, "right", gap=0, size="footnotesize")
    text(c, *f(45, 1.14), "measured range", "muted", size="footnotesize")
    text(c, *f(83, 1.105), "if the law goes on", LINE, size="footnotesize")
