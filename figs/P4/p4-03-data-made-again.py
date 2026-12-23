"""P4, Chapter 3, fig:hon-data-made-again. A hundred invented copies of run 26, each fitted with a free end."""

from _p4_03 import FULL, HIDDEN, T26, fit, frame, gone, np, page, tint

from chb.figlib import figure

_rng = np.random.default_rng(26)
TRUE = gone(T26, 330.2, 339.6, 0.0923)
COPIES = [fit(gone, T26, TRUE + _rng.normal(0, 0.34, 16), (330, 340, 0.09)).b for _ in range(100)]
KS, ES = np.array([b[2] for b in COPIES]), np.array([b[0] for b in COPIES])
assert f"{KS.min():.4f} {KS.max():.4f} {KS.std(ddof=1):.4f}" == "0.0914 0.0932 0.0003"
STEP = 0.00025


@figure("p4-03-data-made-again", size=(FULL, 2.4), kind="graph",
        alt="Left, a histogram of a hundred constants from 0.0914 to 0.0932 with its top at 0.0923. Right, a hundred rings, k against the end: a thin "
            "cloud that leans from the upper left to the lower right. All invented.")
def copies(c):
    page(c, FULL, 2.4)
    edges = np.arange(0.0910, 0.09351, STEP)
    n, _ = np.histogram(KS, edges)
    f = frame(c, (0.0908, 0.0936), (0, 40), (0.95, 0.95, 5.5, 5.1))
    f.axes("k", "\\mathrm{number}", "", "", xticks=(0.091, 0.092, 0.093), yticks=(0, 10, 20, 30), xticklabels=("0.091", "0.092", "0.093"),
           over=0.2)
    for a, m in zip(edges, n, strict=False):
        if m:
            c.path([f(a, 0), f(a + STEP, 0), f(a + STEP, m), f(a, m)], closed=True, color=HIDDEN, width=0.6, fill=tint(HIDDEN, 0.65))
    g = frame(c, (329, 333), (0.0908, 0.0936), (8.0, 0.95, 12.2, 5.1))
    g.axes("E", "k", "mmHg", "1/min", xticks=(329, 330, 331, 332, 333), yticks=(0.091, 0.092, 0.093), over=0.2,
           yticklabels=("0.091", "0.092", "0.093"))
    for e, k in zip(ES, KS, strict=True):
        g.point(e, k, color=HIDDEN, hollow=True, r=1.2)
