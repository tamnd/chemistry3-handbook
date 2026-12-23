"""Q1, Chapter 13, fig:scf-levels-count-twice. The sum of the levels and the energy of helium and beryllium."""
from _q1_13 import FULL, GREY, KINETIC, ONE, bar, frame, num, page, rows

from chb.figlib import figure


@figure("q1-13-levels-count-twice", size=(FULL, 2.7), kind="graph",
        alt="Two pairs of bars that hang down from zero. Helium: the sum of the levels goes down to minus 1.836 hartree and the energy to minus 2.862; the gap is the push, 1.026. "
            "Beryllium: the sum of the levels goes to minus 10.084 and the energy to minus 14.573; the gap is 4.489.")
def gap(c):
    page(c, FULL, 2.7)
    t = {}
    for row in rows("terms.csv"):
        t.setdefault(row["atom"], {})[row["quantity"]] = float(row["value_hartree"])
    he, be = t["He"], t["Be"]
    push = be["J11"] + be["J22"] + 4 * be["J12"] - 2 * be["K12"]
    levels = 2 * (be["level1"] + be["level2"])
    assert abs(levels - be["E"] - push) < 1e-3 and abs(2 * he["level1"] - he["E"] - he["J11"]) < 1e-3
    for x0, name, total, e, low, ticks in ((1.2, "helium", 2 * he["level1"], he["E"], -3, (0, -1, -2, -3)), (8.0, "beryllium", levels, be["E"], -15, (0, -5, -10, -15))):
        f = frame(c, (0, 4), (low, 0), (x0, 0.35, x0 + 5.2, 5.2))
        for y in ticks:
            c.segment(f(0, y), f(3.05, y), color="light" if y else "ink", width=0.6 if y else 1.0)
            c.label(f(0, y), num(y, 0), pos="left", size="footnotesize", tick=True)
        for x, y, colour, words in ((0.25, total, GREY, "sum of levels"), (1.65, e, ONE, "energy")):
            bar(c, *f(x, y), *f(x + 1.2, 0), colour, k=0.6)
            c.text(f(x + 0.6, 0) + (0, 0.35), words)
            c.label(f(x + 0.6, y), num(y, 3), pos="above", gap=3)
        c.segment(f(0.25, total), f(2.95, total), color="muted", width=0.8, dash="dashed")
        c.brace(f(3.0, total), f(3.0, e), f"{total - e:.3f}", color=KINETIC)
        c.text((x0 + 1.95, 6.35), name)
