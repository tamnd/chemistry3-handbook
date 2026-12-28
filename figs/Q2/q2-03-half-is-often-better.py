"""Q2, Chapter 3, fig:bas-half. The mean of the two sums. Data: data/Q2/two-waters, pull.csv."""
from _q2_03 import BAD, FULL, GOOD, HYBRID, SET, STRUT, computed, figure, frame, num, page, table

REFERENCE = -20.87


@figure("q2-03-half-is-often-better", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Eight rows, one for each set. In each row three points: red for the plain difference, green for the difference with the loan taken off, blue for their mean. An upright line is the reference of minus 20.9 kilojoules per mole. In most rows the red and the green point lie on the two sides of the line.")
def half(c):
    page(c, FULL, 3.0)
    data = sorted(((int(r["functions"]), r["set"], float(r["plain_kJ_mol"]), float(r["borrowed_kJ_mol"])) for r in table("two-waters", "pull") if r["method"] == "MP2"), key=lambda r: r[0])
    low, high = min(r[2] for r in data) - 1.5, max(r[3] for r in data) + 1.5
    f = frame(c, (low, high), (0, len(data)), (2.8, 1.05, 11.6, 6.9))
    ticks = [v for v in range(-60, 0, 5) if low < v < high]
    f.axes("", "", grid=True, xticks=ticks, xticklabels=[f"−{-v}" for v in ticks], yticks=[], yticklabels=[])
    c.segment(f(REFERENCE, 0), f(REFERENCE, len(data)), color="muted", width=1.2, dash="dashed")
    for i, (_, basis, plain, lent) in enumerate(data):
        y, mean = len(data) - 0.5 - i, (plain + lent) / 2
        c.segment(f(plain, y), f(lent, y), color="muted", width=0.8)
        for v, colour in ((plain, BAD), (lent, GOOD), (mean, HYBRID)):
            computed(c, f(v, y), colour, r=2.7)
        c.text((2.65, f(0, y)[1]), STRUT + SET[basis], pos="left", gap=0)
        c.text((11.8, f(0, y)[1]), STRUT + "mean " + num(mean, 1), pos="right", gap=0, color=HYBRID)
    c.text((7.2, 0.25), STRUT + "energy of the pair, kJ/mol")
    c.text((f(REFERENCE, 0)[0], 7.2), STRUT + "reference, −20.9")
