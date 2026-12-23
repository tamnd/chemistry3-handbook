"""S15, Chapter 7, fig:run-box-with-a-rest. The still of the moving figure box-with-a-rest: six H2 and four O2, step by step."""

from _s15 import MARK, STRUT, page, runs_out
from _s15_06 import group
from _s15_07 import run

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

START = {"H2": 6, "O2": 4}
assert run({"H2": 2, "O2": 1}, {"H2O": 2}, START) == ("H2", {"H2O": 6.0}, {"H2": 0.0, "O2": 1.0}, 3.0)


@figure("s15-07-box-with-a-rest", size=(FULL, 2.75), kind="drawing",
        alt="Four boxes side by side: the start and the box after each of three steps. H2 goes from 6 to 4, 2 and 0. O2 goes from 4 to 3, 2 and 1. H2O goes from 0 to 2, 4 and 6. "
            "In the last box the place of the hydrogen has a dashed border, and one O2 is left over.")
def f(c):
    page(c, FULL, 2.75)
    for k in range(4):
        x = 0.15 + 3.38 * k
        n = {"H2": START["H2"] - 2 * k, "O2": START["O2"] - k, "H2O": 2 * k}
        ch.box(c, x, 2.1, x + 2.95, 6.15)
        c.text((x + 1.475, 6.55), STRUT + ("start" if k == 0 else f"step {k}"), color=MARK)
        if k:
            c.arrow((x - 0.4, 4.1), (x - 0.05, 4.1), color=MARK, width=1.3)
        if n["H2"]:
            group(c, x + 0.7, 5.2, "H2", n["H2"], 0.2, 2, 0.12, 0.5)
        else:
            runs_out(c, x + 0.15, 4.45, x + 1.35, 5.9)
        group(c, x + (2.2 if n["O2"] < 4 else 2.08), 5.2, "O2", n["O2"], 0.2, 1 if n["O2"] < 4 else 2, 0.08, 0.55)
        if n["H2O"]:
            group(c, x + 1.475, 3.2, "H2O", n["H2O"], 0.22, 3, 0.12, 0.85)
        for j, (s, name) in enumerate((("H2", r"H$_2$"), ("O2", r"O$_2$"), ("H2O", r"H$_2$O"))):
            c.text((x + 1.25, 1.6 - 0.5 * j), STRUT + name, pos="left", gap=0)
            c.text((x + 1.75, 1.6 - 0.5 * j), STRUT + str(n[s]), color=MARK if n[s] == 0 else "ink")
