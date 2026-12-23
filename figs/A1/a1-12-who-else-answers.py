"""A1, Chapter 12, fig:elc-rivals. How much one unit of a rival counts for, at three electrodes."""

from _a1_12 import ANALYTE, PRODUCT, STRUT, TITRANT, W, WRONG, dot, math, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

# the coefficients of Harvey, Analytical Chemistry 2.1, Section 11.2, tables of electrodes
ROWS = (("potassium", TITRANT, ((1.9, "Rb", "1.9"), (0.38, "Cs", "0.38"), (1e-4, "Li", "0.0001"))),
        ("chloride", ANALYTE, ((1e6, "iodide", "1,000,000"), (100, "bromide", "100"), (0.01, "hydroxide", "0.01"))),
        ("fluoride", PRODUCT, ((0.1, "hydroxide", "0.1"),)))


@figure("a1-12-who-else-answers", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Three rows on an axis in factors of ten. Electrode for potassium: rubidium at 1.9, caesium at 0.38, lithium at 0.0001. Electrode for chloride: iodide at a million, bromide at 100, hydroxide at "
            "0.01. Electrode for fluoride: hydroxide at 0.1. A line stands at 1.")
def rivals(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (-5, 7), (0, 3), box=(2.3, 1.1, W - 0.4, 5.75))
    c.polygon([f(0, 0), f(7, 0), f(7, 3), f(0, 3)], fill="#FBEAEE", color=None, layer=0)
    c.segment(f(-5, 0), f(7, 0), color="ink", width=1.0)
    for k in range(-4, 7, 2):
        c.segment(f(k, 0), f(k, 0) + (0, -0.12), color="ink", width=0.9)
        c.text(f(k, 0) + (0, -0.4), "1" if k == 0 else f"$10^{{{k}}}$", size="footnotesize")
    c.segment(f(0, 0), f(0, 3), color=WRONG, width=1.4)
    c.text(f(0, 3) + (0.15, 0.3), STRUT + "the rival is seen better", pos="right", gap=0, color=WRONG)
    c.text(f(0, 3) + (-0.15, 0.3), STRUT + "the ion itself is seen better", pos="left", gap=0)
    c.text((W - 0.4, 0.2), STRUT + "one unit of the rival counts for", pos="left", gap=0)
    for row, (name, ink, rows) in enumerate(ROWS):
        y = 2.5 - row
        c.path([f(-5, y), f(7, y)], color="light", width=0.8, layer=0)
        c.text((2.1, f(0, y)[1]), STRUT + name, pos="left", gap=0, color=ink)
        for v, who, num in rows:
            x = math.log10(v)
            c.segment(f(0, y), f(x, y), color=ink, width=1.4)
            dot(c, *f(x, y), ink, 0.13)
            side = "right" if who == "Rb" else "left" if who in ("Cs", "Li", "hydroxide") else "below"
            if side == "below":
                c.text(f(x, y) + (-0.35 if who == "iodide" else 0, 0), STRUT + f"{who} {num}", pos="below", gap=6)
            else:
                c.text(f(x, y), STRUT + f"{who} {num}", pos="above right" if side == "right" else "above left", gap=3)
    c.text((2.1, f(0, 3)[1] + 0.3), STRUT + "made for", pos="left", gap=0, color="mutedtext")
