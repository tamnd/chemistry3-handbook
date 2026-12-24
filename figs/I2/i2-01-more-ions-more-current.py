"""I2, Chapter 1, fig:wer-more-ions. Five formula units in each box give 10, 15 and 20 ions."""

from _i2_01 import page, panel, strew, tint

from chb.figlib import FULL, figure

COLOURS = "real"
UNITS = 5


@figure("i2-01-more-ions-more-current", size=(FULL, 2.1), aspect="auto", kind="particles",
        alt="Three boxes with five formula units each. In the first, five large pieces with charge plus and five small minus ions, together "
            "10. In the second, five large pieces with charge 2 plus and ten small minus ions, together 15. In the third, five large pieces "
            "with charge 3 plus and fifteen small minus ions, together 20.")
def more_ions_more_current(c):
    page(c, FULL, 2.1)
    for n in (1, 2, 3):
        x = 0.1 + 4.45 * (n - 1)
        panel(c, x, 0.1, x + 4.3, 5.2)
        c.polygon([(x + 0.1, 1.2), (x + 4.2, 1.2), (x + 4.2, 5.1), (x + 0.1, 5.1)], fill="#EFF6FF", color=None, width=0)
        sizes = [0.42] * UNITS + [0.21] * UNITS * n
        for p, size in zip(strew(sizes, x + 0.15, 1.25, x + 4.15, 5.05, seed=n + 1), sizes, strict=True):
            big = size > 0.3
            hue = "#2563EB" if big else "#15803D"
            c.circle(p, size, fill=tint(hue, 0.7), color=hue, width=1.0)
            c.label(p, ("" if n == 1 else str(n)) + "+" if big else "-", pos="center", size="footnotesize", tick=True, gap=0)
        c.text((x + 2.15, 0.62), rf"\strut {UNITS} large and {UNITS * n} small: \textbf{{{UNITS * (n + 1)}}} ions", gap=0)
