"""A1, Chapter 11, fig:cal-problem-lie. One page of a report with a table, a line through zero and four sentences."""

from _a1_11 import ANALYTE, STRUT, dots, page, plot

from chb.figlib import FULL, figure

X, Y = (0, 2, 4, 6, 8, 10), (0.020, 0.111, 0.199, 0.291, 0.380, 0.471)
K = sum(x * y for x, y in zip(X, Y, strict=True)) / sum(x * x for x in X)
assert round(K, 4) == 0.0478
SAID = ("1. The glasses were read in a mixed order.", "2. Each glass got its own portion from the stock.", "3. The line goes through zero, because no dye", r"\quad gives no signal.",
        r"4. The result is $A = 0.0478\,c$ with $r^2 = 0.995$.")


@figure("a1-11-problem-lie-eleven", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="A page of a report. On top a table: 0, 2, 4, 6, 8 and 10 milligrams per litre gave 0.020, 0.111, 0.199, 0.291, 0.380 and 0.471. Below left, the points with a line through zero. Below right four sentences: mixed "
            "order; own portion from the stock; the line goes through zero, because no dye gives no signal; the result with r squared 0.995.")
def report(c):
    page(c, FULL, 2.75)
    c.polygon([(0.05, 0.05), (13.4, 0.05), (13.4, 6.9), (0.05, 6.9)], fill="#FFFEFA", color="muted", width=0.9)
    c.text((0.4, 6.35), STRUT + "mg/L", pos="right", color="mutedtext")
    c.text((0.4, 5.75), STRUT + "signal", pos="right", color="mutedtext")
    for k, (x, y) in enumerate(zip(X, Y, strict=True)):
        c.text((3.0 + 1.85 * k, 6.35), str(x))
        c.text((3.0 + 1.85 * k, 5.75), f"{y:.3f}", color=ANALYTE)
    c.segment((0.4, 6.05), (13.05, 6.05), color="light", width=0.8)
    f = plot(c, (1.0, 1.2, 5.3, 4.6), (0, 10.8), (0, 0.52), (0, 5, 10), (0, 0.2, 0.4), "mg/L", "signal")
    f.curve(lambda t: K * t, 0, 10.7, color=ANALYTE, width=1.8)
    dots(f, X, Y)
    for k, t in enumerate(SAID):
        c.text((5.75, 4.4 - 0.72 * k), STRUT + t, pos="right", size="small")
