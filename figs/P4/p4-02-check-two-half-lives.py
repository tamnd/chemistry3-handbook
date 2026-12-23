"""P4, Chapter 2, fig:fad-check-two-half-lives. Three runs with marks at a half and at a quarter: orders 2, 1/2 and 1."""

from _p4_02 import FULL, frame, left, page, when

from chb.figlib import figure

RUNS = (("A", 2, 10.0), ("B", 0.5, 14.0), ("C", 1, 10.0))
assert [round(h * when(n, 0.25)) for _, n, h in RUNS] == [30, 24, 20]


@figure("p4-02-check-two-half-lives", size=(FULL, 2.0), kind="graph",
        alt="Three graphs of the part that is left against minutes. Run A is at a half after 10 minutes and at a quarter after 30. Run B is at a half "
            "after 14 and at a quarter after 24. Run C is at a half after 10 and at a quarter after 20.")
def three(c):
    page(c, FULL, 2.0)
    for i, (name, n, h) in enumerate(RUNS):
        x0 = 0.95 + 4.5 * i
        f = frame(c, (0, 40), (0, 1), (x0, 0.85, x0 + 3.1, 4.1))
        a, b = h, h * when(n, 0.25)
        f.axes("t" if i == 2 else "", "c/c_0", "min" if i == 2 else "", xticks=(0, a, b, 40), xticklabels=["0", f"{a:.0f}", f"{b:.0f}", "40"], yticks=(0, 0.25, 0.5, 1),
               yticklabels=["0", "0.25", "0.5", "1"], over=0.2)
        f.curve(lambda t, n=n, h=h: left(n, t / h), 0, 40, color="ink", width=1.5)
        for t, y in ((a, 0.5), (b, 0.25)):
            c.helper(f(0, y), f(t, y))
            c.helper(f(t, 0), f(t, y))
            c.point(f(t, y), color="ink", r=2.0)
        c.label(f(30, 0.85), name, pos="center")
