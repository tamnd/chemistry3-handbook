"""B3, Chapter 9, fig:rbs-check-lowered. Two helpers that make a step faster at 25 °C, one by order and one by heat. The numbers are invented."""

from _b3 import EDGE, note, page
from _b3_01 import plot, words
from chb.figlib import FULL, figure

R = 8.314e-3


@figure("b3-09-check-what-is-lowered", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Two graphs of the rate on a scale of powers of ten against the temperature from 0 to 50 degrees. In A the line with the helper runs parallel to the line without it. In B it is less steep, and the two come nearer to each other when it gets warm.")
def lowered(c):
    page(c, FULL, 2.9)
    x25 = 1 / 298.15
    def rate(shift, heat, t):
        """log10 of the rate; at 25 °C the step without help has the value 0."""
        return shift + heat / (R * 2.302585) * (x25 - 1 / (t + 273.15))
    for j, (name, heat) in enumerate((("A", 70.0), ("B", 14.0))):
        x = 1.15 + 6.8 * j
        at = plot(c, x, 1.35, 5.3, 4.6, (0, 50), (-2, 10), (0, 10, 20, 30, 40, 50), (-2, 0, 2, 4, 6, 8), "temperature (\u00b0C)", "" if j else "", ywords=["1" if k == 0 else f"$10^{{{k}}}$" for k in (-2, 0, 2, 4, 6, 8)])
        c.path([at(t, rate(0, 70.0, t)) for t in range(0, 51, 2)], color=EDGE, width=2.0, dash="dashed")
        c.path([at(t, rate(7.3, heat, t)) for t in range(0, 51, 2)], color="#7C3AED", width=2.4)
        words(c, x + 0.1, 6.6, f"{name}, relative rate", "right")
        p, q = at(30, rate(0, 70.0, 30)), at(30, rate(7.3, heat, 30))
        words(c, p[0], p[1] - 0.45, "without help", colour="mutedtext")
        words(c, q[0], q[1] + 0.5 if j else q[1] + 0.62, "with a helper", colour="#7C3AED")
    note(c, 13.3, 7.0)
