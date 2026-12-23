"""A1, Chapter 9, fig:grv-check-mixing. Four ways to the same solid, as a table with small pictures."""

from _a1_09 import ANALYTE, STRUT, W, head, page

from chb.figlib import FULL, figure

H = 2.35
ROWS = (("A", "0.01 mol/L", "warm", "in drops, stirred", "at once"), ("B", "0.1 mol/L", "cold", "in one pour", "at once"),
        ("C", "0.01 mol/L", "warm", "in drops, stirred", "after a night"), ("D", "0.1 mol/L", "cold", "in drops, stirred", "at once"))


@figure("a1-09-check-which-mixing", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with four rows: " + " ".join(f"{k}: solutions of {a}, {b}, the second one goes in {d}, filtered {e}." for k, a, b, d, e in ROWS))
def recipes(c):
    page(c, FULL, H)
    xs = (0.55, 2.45, 4.85, 8.1, 11.75)
    head(c, xs[1:], 5.45, ("both solutions", "glass", "the second goes in", "filtered"))
    for i, row in enumerate(ROWS):
        y = 4.45 - 1.12 * i
        c.polygon([(0.1, y - 0.5), (W - 0.1, y - 0.5), (W - 0.1, y + 0.5), (0.1, y + 0.5)], fill="#FFFDF3" if i % 2 == 0 else "#F8FAFC", color="light", width=0.8)
        c.text((xs[0], y), STRUT + f"\\textbf{{{row[0]}}}")
        for x, t in zip(xs[1:], row[1:], strict=True):
            c.text((x, y), STRUT + t)
        u = 6.35
        if "pour" in row[3]:
            c.polygon([(u - 0.13, y + 0.36), (u + 0.13, y + 0.36), (u + 0.13, y - 0.02), (u + 0.27, y - 0.02), (u, y - 0.36), (u - 0.27, y - 0.02), (u - 0.13, y - 0.02)], fill=ANALYTE, color=None)
        else:
            for k in (-1, 0, 1):
                c.circle((u, y + 0.25 * k), 0.07, n=16, fill=ANALYTE, color=None)
