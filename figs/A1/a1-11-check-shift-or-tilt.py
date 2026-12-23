"""A1, Chapter 11, fig:cal-check-shift-tilt. Four samples with the line of the water and the line in the matrix."""

from _a1_11 import SOUP, STRUT, WATER, page, plot

from chb.figlib import FULL, figure

FOUR = (("A", lambda t: 0.034 * t), ("B", lambda t: 0.05 * t), ("C", lambda t: 0.045 + 0.05 * t), ("D", lambda t: 0.04 + 0.066 * t))


@figure("a1-11-check-shift-or-tilt", size=(FULL, 1.95), aspect="auto", kind="graph",
        alt="Four small plots, each with a grey and a red line. A: both begin at zero, and the red one is flatter. B: they lie on each other. C: the red one runs beside the grey one, higher everywhere. D: the red one begins "
            "higher and is steeper.")
def four(c):
    page(c, FULL, 1.95)
    for k, (name, fn) in enumerate(FOUR):
        x0 = 0.3 + 3.35 * k
        f = plot(c, (x0, 0.85, x0 + 2.8, 3.95), (0, 4.2), (0, 0.32), (), (), "mg/L", drop=0.4)
        f.curve(lambda t: 0.05 * t, 0, 4.0, color=WATER, width=3.6 if name == "B" else 2.2)
        f.curve(fn, 0, 4.0, color=SOUP, width=1.5 if name == "B" else 2.2, dash="dashed" if name == "B" else "solid")
        c.text((x0 + 1.4, 4.45), STRUT + r"\textbf{" + name + "}")
