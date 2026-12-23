"""P4, Chapter 12, fig:cro-salt-1979. Persulfate with iodide at 25 °C (data/P4/salt-1979): lg k against the root of I."""

from _p4_12 import FULL, HIDDEN, ROOT, USED, frame, math, np, os, page, pl

from chb.figlib import figure

_t = pl.read_table(os.path.join(ROOT, "data", "P4", "salt-1979", "extract", "table-2.csv"))
X = np.sqrt(np.array(_t["I_mol_per_L"], float))
Y = np.log10(np.array(_t["k25_1e-3_per_min"], float))
B, A = np.polyfit(X, Y, 1)
assert len(X) == 8 and abs(B - 1.215) < 0.005


@figure("p4-12-salt-data-1979", size=(FULL, 2.75), kind="graph",
        alt="Eight filled points from 0.46 to 1.03 on the axis of the root of the ionic strength, close to a solid straight line. A dashed line through the "
            "first point is steeper, and at the right end it stands far above the points.")
def data(c):
    page(c, FULL, 2.75)
    f = frame(c, (0.4, 1.1), (0, 1.2), (1.7, 1.1, 12.3, 6.1))
    f.axes(r"\sqrt{I}", r"\lg k", r"(\mathrm{mol/L})^{1/2}", r"k\ \text{in}\ 10^{-3}\ \mathrm{min^{-1}}", xticks=(0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1),
           yticks=(0, 0.4, 0.8, 1.2))
    f.curve(lambda x: A + B * x, 0.42, 1.06, color=USED, width=1.8)
    f.curve(lambda x: Y[0] + 2.04 * (x - X[0]), 0.45, 1.03, color=HIDDEN, width=1.5, dash="dashed")
    for x, y in zip(X, Y, strict=True):
        f.point(x, y, color="ink", r=2.7)
    c.text(tuple(f(0.77, 0.72)), "slope of the law, 2.04", pos="left", gap=6, color=HIDDEN)
    c.text(tuple(f(0.86, 0.42)), "slope of the points, 1.2", pos="right", gap=0, color=USED)
