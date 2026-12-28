"""Q2, Chapter 3, fig:bas-problem-label. The bells of one set for hydrogen. Data: data/Q2/set-trials, exponents.csv."""
from _q2_03 import FULL, figure, page, printed, table


@figure("q2-03-problem-label", size=(FULL * 0.75, 1.65), kind="drawing",
        alt="A table with the lines of a set for hydrogen. Function 1, kind s: exponents 18.7311, 2.82539 and 0.640122 with the weights 0.0335, 0.2347 and 0.8138. Function 2, kind s: exponent 0.161278 with the weight 1.")
def label(c):
    page(c, FULL * 0.75, 1.65)
    b = [(r["kind"], r["function"], float(r["exponent"]), float(r["weight"])) for r in table("set-trials", "exponents") if r["set"] == "6-31g" and r["atom"] == "H"]
    assert [x[1] for x in b] == ["1", "1", "1", "2"]
    body = [(n if i in (0, 3) else "", k if i in (0, 3) else "", f"{g:.6g}", f"{w:.4f}" if i < 3 else "1") for i, (k, n, g, w) in enumerate(b)]
    printed(c, 0.1, 4.0, (2.3, 1.7, 3.1, 2.7), ("function", "kind", "exponent", "weight"), body, step=0.74, left=())
