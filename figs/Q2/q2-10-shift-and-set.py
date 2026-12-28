"""Q2, Chapter 10, fig:irn-sets. Four carbon atoms with B3LYP and three sets, and the measured shifts."""

from _q2_10 import CARBON, FULL, HYBRID, MARK, MEASURED, SMALL, carbon, page, pl, tint, tms, words

from chb.figlib import figure


SETS = ("3-21g", "6-31g*", "6-311g**")
ATOMS = (("acetone", "CO", "C=O of acetone"), ("ethanol-anti", "CH2", "CH$_2$ of ethanol"), ("acetone", "CH3", "CH$_3$ of acetone"), ("ethanol-anti", "CH3", "CH$_3$ of ethanol"))


@figure("q2-10-shift-and-set", size=(FULL, 3.0), kind="graph",
        alt="Four rows of computed minus measured shift, one for each carbon atom of acetone and ethanol, each with three rings for the sets 3-21G, 6-31G* "
            "and 6-311G**. The rings of the C=O carbon atom move most from set to set.")
def fig(c):
    page(c, FULL, 3.0)
    values = []
    for m, k, name in ATOMS:
        want = CARBON[m.replace("-anti", "")][k]
        values.append([tms(("B3LYP", b)) - carbon(m, ("B3LYP", b))[k] - want for b in SETS])
    flat = [v for r in values for v in r]
    lo, hi = 10 * int(min(0, min(flat)) / 10 - 1), 10 * int(max(0, max(flat)) / 10 + 1)
    f = pl.Frame(c, (lo, hi), (0, 4), box=(3.9, 1.35, 12.2, 6.2))
    c.segment(f(lo, 0), f(hi, 0), width=0.9)
    for t in range(lo, hi + 1, 10):
        c.segment(f(t, 0), (f(t, 0)[0], 1.25), width=0.8)
        words(c, f(t, 0)[0], 1.0, str(t).replace("-", "$-$"), size=SMALL)
    c.segment(f(0, 0), f(0, 4), color=MEASURED, width=1.2)
    words(c, f(0, 0)[0], 6.45, "measured", size=SMALL)
    words(c, 8.05, 0.4, "computed minus measured / ppm")
    for i, ((m, k, name), r) in enumerate(zip(ATOMS, values)):
        y = f(0, 3.5 - i)[1]
        words(c, 3.7, y, name, pos="left")
        words(c, 12.4, y, f"{CARBON[m.replace('-anti', '')][k]:g}", pos="right", size=SMALL)
        for j, v in enumerate(r):
            yy = y + 0.3 - 0.3 * j
            c.segment((f(0, 0)[0], yy), (f(v, 0)[0], yy), color=HYBRID, width=0.6)
            c.circle((f(v, 0)[0], yy), 0.1, color=HYBRID, width=1.0, fill=("white", tint(HYBRID, 0.6), HYBRID)[j], layer=MARK)
    for j, n in enumerate(("3-21G", "6-31G*", "6-311G**")):
        c.circle((4.1 + 2.6 * j, 7.1), 0.1, color=HYBRID, width=1.0, fill=("white", tint(HYBRID, 0.6), HYBRID)[j], layer=MARK)
        words(c, 4.35 + 2.6 * j, 7.1, n, pos="right")
