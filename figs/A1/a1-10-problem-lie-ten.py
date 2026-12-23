"""A1, Chapter 10, fig:bee-lie. A page from a notebook with a column that has a wrong name, and the straight line of its writer."""

from _a1_10 import ANALYTE, STRUT, TARTRAZINE, W, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

C = (0, 2, 4, 6, 8)
T = [10 ** (-TARTRAZINE * c) for c in C]
WORDS = ("1.00", "0.78", "0.61", "0.48", "0.38")
assert [f"{t:.2f}" for t in T] == list(WORDS)
UNKNOWN = 8 * (1 - 0.55) / (1 - 0.38)
assert f"{UNKNOWN:.1f}" == "5.8"


@figure("a1-10-problem-lie-ten", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A page from a notebook. A table: concentration 0, 2, 4, 6, 8 mg/L and absorbance 1.00, 0.78, 0.61, 0.48, 0.38, with the unknown at 0.55. Beside it a graph with the five "
            "points, a straight line from the first to the last, and the unknown read as 5.8 mg/L.")
def lie(c):
    page(c, FULL, 3.0)
    c.polygon([(0.1, 0.1), (13.36, 0.1), (13.36, 7.5), (0.1, 7.5)], fill="#FFFBEB", color="#C9B36B", width=0.8)
    c.text((1.35, 6.9), STRUT + "mg/L")
    c.text((3.55, 6.9), STRUT + "absorbance")
    c.segment((0.5, 6.5), (4.9, 6.5), color="ink", width=0.9)
    for k, (conc, words) in enumerate([*zip(C, WORDS, strict=True), ("unknown", "0.55")]):
        y = 5.95 - 0.8 * k
        c.text((1.35, y), STRUT + str(conc), color=ANALYTE if k == 5 else "ink")
        c.text((3.55, y), STRUT + words, color=ANALYTE if k == 5 else "ink")
    c.segment((2.45, 1.5), (2.45, 7.2), color="muted", width=0.7)
    f = ph.Frame(c, (0, 9), (0, 1.1), box=(6.2, 1.4, 12.9, 6.6))
    f.axes("", "", "", "", xticks=(0, 2, 4, 6, 8), xticklabels=("0", "2", "4", "6", "8"), yticks=(0, 0.5, 1.0), yticklabels=("0", "0.5", "1"), grid=True)
    f.curve(((0, 8), (1.0, 0.38)), color="ink", width=1.4)
    for p in f.pts(C, [float(w) for w in WORDS]):
        c.circle(p, 0.1, fill="ink", color=None)
    p = f(UNKNOWN, 0.55)
    c.segment((6.2, p[1]), p, color=ANALYTE, width=1.2, dash="dashed")
    c.arrow(p, (p[0], 1.45), color=ANALYTE, width=1.2)
    c.text((p[0] + 0.15, 2.0), STRUT + "5.8", pos="right", color=ANALYTE)
    c.text((12.9, 0.5), STRUT + "mg/L", pos="left", color="mutedtext")
    c.text((5.5, 7.0), STRUT + "absorbance", pos="right", color="mutedtext")
