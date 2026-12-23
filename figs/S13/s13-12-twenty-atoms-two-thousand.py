"""S13, Chapter 12, fig:dec-twenty-atoms-two-thousand. The share that is left in one run with 20 atoms and one with 2000."""

from _s13 import page
from _s13_12 import LIVE, run

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

STEPS = [k / 100 for k in range(501)]
FEW, MANY = (run(n, STEPS, seed=12) for n in (20, 2000))
assert [len(FEW[100 * k]) for k in range(6)] == [20, 10, 3, 1, 0, 0]
assert [len(MANY[100 * k]) for k in range(6)] == [2000, 996, 504, 252, 115, 61]


@figure("s13-12-twenty-atoms-two-thousand", size=(FULL, 2.5), kind="graph",
        alt="Two graphs of the share that is left against the time in half-lives. With 20 atoms the line falls in rough steps: 10 "
            "atoms are left after one half-life, 3 after two, 1 after three. With 2000 atoms the line lies on the smooth curve of "
            "the rule, with 996, 504 and 252 atoms.")
def two(c):
    page(c, FULL, 2.5)
    for x0, runs, n in ((1.0, FEW, 20), (7.9, MANY, 2000)):
        f = ph.Frame(c, (0, 5), (0, 1.1), box=(x0, 1.3, x0 + 5.1, 5.2))
        f.axes("", r"\text{Share left}", "", "", xticks=range(6), yticks=(0, 0.5, 1))
        c.curve(f.fn(lambda t: 0.5 ** t), color="ink", width=0.7)
        c.path(f.pts(*zip(*steps(runs, n), strict=True)), color=LIVE, width=1.5)
        c.text((x0 + 3.4, 4.7), f"{n} atoms")
        c.text((x0 + 2.55, 0.45), "Time (half-lives)")


def steps(runs, n):
    """The corners of the steps, so that the line goes down at once when an atom decays."""
    out = [(0.0, 1.0)]
    for t, r in zip(STEPS, runs, strict=True):
        if len(r) / n != out[-1][1]:
            out += [(t, out[-1][1]), (t, len(r) / n)]
    return [*out, (5.0, out[-1][1])]
