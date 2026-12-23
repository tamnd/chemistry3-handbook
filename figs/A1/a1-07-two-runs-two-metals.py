"""A1, Chapter 7, fig:edt-two-runs. The volumes of two runs and what they count (still picture of choose-the-conditions)."""

from _a1_07 import CA, MG, STRUT, page, tint

from chb.figlib import FULL, figure

BOTH, ONE = 12.50, 8.00
assert abs(BOTH * 0.0100 / 50 * 1000 - 2.50) < 1e-9 and abs(ONE * 0.0100 / 50 * 1000 - 1.60) < 1e-9


@figure("a1-07-two-runs-two-metals", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Two bars on a scale of millilitres of EDTA. The run at pH 10 needs 12.50 mL for calcium and magnesium together. The run at pH 12 needs 8.00 mL for calcium. The difference is 4.50 mL, or 0.90 mmol/L of magnesium.")
def runs(c):
    page(c, FULL, 2.2)
    x0, cm, h = 2.6, 0.78, 0.4

    def bar(a, b, y, colour, words, hatch=False):
        c.polygon([(x0 + cm * a, y - h), (x0 + cm * b, y - h), (x0 + cm * b, y + h), (x0 + cm * a, y + h)], fill="white" if hatch else tint(colour, 0.75), color=colour, width=1.2)
        c.text((x0 + cm * (a + b) / 2, y), STRUT + words, color=colour)
    c.text((x0 - 0.25, 4.6), STRUT + "run at pH 10", pos="left", gap=0)
    bar(0, BOTH, 4.6, "#475569", "both metals, 2.50 mmol/L")
    c.text((x0 - 0.25, 2.95), STRUT + "run at pH 12", pos="left", gap=0)
    bar(0, ONE, 2.95, CA, "calcium, 1.60 mmol/L")
    bar(ONE, BOTH, 2.95, MG, "Mg, 0.90", hatch=True)
    for v in (ONE, BOTH):
        c.segment((x0 + cm * v, 1.45), (x0 + cm * v, 4.6 - h if v == BOTH else 2.95 - h), color="#9AA3AF", width=0.8, dash="dashed")
    c.arrow((x0, 1.3), (x0 + cm * 13.4, 1.3), width=1.1)
    for t in range(0, 13, 2):
        c.segment((x0 + cm * t, 1.2), (x0 + cm * t, 1.4), width=0.9)
        c.text((x0 + cm * t, 0.9), str(t))
    c.text((x0 + cm * 6, 0.35), STRUT + "volume of EDTA in mL", color="mutedtext")
    c.text((x0 + cm * (ONE + BOTH) / 2, 3.72), STRUT + "4.50 mL", color=MG)
