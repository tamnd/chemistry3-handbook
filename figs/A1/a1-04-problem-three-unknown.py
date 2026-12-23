"""A1, Chapter 4, the figure of the problem with three diagrams without names."""

from _a1_04 import LINE, PKA, page, shares

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = (("A", PKA["tartaric acid"]), ("B", (6.352, 10.329)), ("C", PKA["ammonium"]))


@figure("a1-04-problem-three-unknown", size=(FULL, 3.55), aspect="auto", kind="graph",
        alt="Three diagrams of shares against the pH from 0 to 14. In A there are three curves, with crossings near 3.0 and 4.4. In B there are three curves, with crossings "
            "near 6.4 and 10.3. In C there are two curves, which cross near 9.3.")
def three(c):
    page(c, FULL, 3.55)
    for i, (name, pka) in enumerate(ROWS):
        y0 = 6.35 - 2.72 * i
        f = ph.Frame(c, (0, 14), (0, 100), box=(1.6, y0, 13.1, y0 + 1.85))
        f.axes("", "", "", "", xticks=range(15), yticks=(0, 50, 100), grid=True)
        for k in range(len(pka) + 1):
            f.curve(lambda p, k=k, pka=pka: 100 * shares(pka, p)[k], color=LINE[(0, 2, 3)[k]], width=2.2, n=300)
        c.text((0.35, y0 + 0.95), f"\\textbf{{{name}}}")
