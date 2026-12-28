"""Q2, Chapter 2, fig:lev-errors. The errors of eleven methods for fifteen reactions. Data: data/Q2/methods-15, errors.csv."""
from _q2_02 import COLOUR, FULL, INK, STRUT, computed, figure, frame, level, page, table

EDGE = 130


def boxes():
    out = {}
    for r in table("methods-15", "errors"):
        out.setdefault((r["method"], r["set"]), []).append((float(r["error_kJ_mol"]), r["reaction"]))
    return sorted(out.items(), key=lambda kv: -sum(abs(e) for e, _ in kv[1]))


@figure("q2-02-errors-for-fifteen-reactions", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Eleven rows, one for each method with its set. In each row fifteen points for the errors of fifteen reactions, to the left and to the right of zero. In the upper rows the points lie far apart, and in the lowest row they lie close to zero.")
def errors(c):
    page(c, FULL, 3.6)
    f = frame(c, (-EDGE, EDGE), (0, 11), (3.5, 1.05, 12.3, 8.75))
    f.axes("", "", grid=True, xticks=[-100, -50, 0, 50, 100], xticklabels=["−100", "−50", "0", "50", "100"], yticks=[], yticklabels=[])
    c.segment(f(0, 0), f(0, 11), color=INK, width=1.2)
    for i, ((m, basis), found) in enumerate(boxes()):
        y = 10.5 - i
        c.text((3.35, f(0, y)[1]), STRUT + level(m, basis), pos="left", gap=0, color=COLOUR[m])
        inside = sorted(e for e, _ in found if abs(e) <= EDGE)
        for e in inside:
            computed(c, f(e, y), COLOUR[m], r=2.2)
        for side in (-1, 1):
            n = sum(side * e > EDGE for e, _ in found)
            if n:
                at = f(side * EDGE, y)
                c.arrow((at[0] - 0.25 * side, at[1]), (at[0] + 0.1 * side, at[1]), color=COLOUR[m], width=1.2)
                c.text((at[0] + 0.2 * side, at[1]), STRUT + str(n), pos="right" if side > 0 else "left", gap=0, color=COLOUR[m])
    c.text((7.9, 0.25), STRUT + "computed minus reference, kJ/mol")
