"""Q2, Chapter 2, fig:lev-other. Six methods and two questions. Data: data/Q2/methods-15 and data/Q2/alkane-shapes, errors.csv."""
from _q2_02 import COLOUR, FULL, STRUT, computed, figure, level, page, table

SHIFT = {}


def mean(folder):
    out = {}
    for r in table(folder, "errors"):
        out.setdefault((r["method"], r["set"]), []).append(abs(float(r["error_kJ_mol"])))
    return {k: sum(v) / len(v) for k, v in out.items()}


@figure("q2-02-same-method-other-question", size=(FULL, 3.0), kind="drawing",
        alt="Two upright scales. The left one has the mean error for fifteen reactions, the right one for fifteen gaps between shapes. A line joins the two places of each method, and some of the lines cross.")
def other(c):
    page(c, FULL, 3.0)
    left, right = mean("methods-15"), mean("alkane-shapes")
    both = [k for k in right if k in left]
    top, x0, x1 = [max(s[k] for k in both) for s in (left, right)], 4.4, 9.0
    for x, high, words in ((x0, top[0], "fifteen reactions"), (x1, top[1], "fifteen gaps")):
        c.arrow((x, 0.6), (x, 6.6), color="muted", width=1.0)
        c.text((x, 7.1), STRUT + words)
        c.text((x, 0.3), STRUT + "0", color="muted")
    for k in both:
        a, b = (x0, 0.6 + 5.5 * left[k] / top[0]), (x1, 0.6 + 5.5 * right[k] / top[1])
        c.segment(a, b, color=COLOUR[k[0]], width=1.2, dash="dashed" if k[0] == "B3LYP" else "solid")
        computed(c, a, COLOUR[k[0]], r=2.6)
        computed(c, b, COLOUR[k[0]], r=2.6)
        ya, yb = (p[1] + SHIFT.get((k, s), 0) for s, p in (("left", a), ("right", b)))
        c.text((a[0] - 0.25, ya), STRUT + f"{level(*k)}  {left[k]:.1f}", pos="left", gap=0, color=COLOUR[k[0]], size="small")
        c.text((b[0] + 0.25, yb), STRUT + f"{right[k]:.2f}  {level(*k)}", pos="right", gap=0, color=COLOUR[k[0]], size="small")
