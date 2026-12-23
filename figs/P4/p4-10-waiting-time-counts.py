"""P4, Chapter 10, fig:whl-waiting. The wait against the amount of the inhibitor, for the chain of the example."""

from _p4_10 import BACK, WIDE, frame, page

from chb.figlib import figure

wait = lambda a: a * 1e-6 / (2 * 1.0e-9) / 60                                  # noqa: E731  µmol/L to minutes
assert round(wait(3.6)) == 30


@figure("p4-10-waiting-time-counts", size=(WIDE, 2.4), kind="graph",
        alt="The wait in minutes against the amount of the inhibitor from 0 to 8 micromol per litre. A straight line through zero. At 3.6 "
            "micromol per litre the wait is 30 minutes, and at 7.2 it is 60.")
def waiting(c):
    page(c, WIDE, 2.4)
    f = frame(c, (0, 8), (0, 70), (1.05, 0.95, 7.6, 5.3))
    f.axes("[\\mathrm{In}]_0", "t_\\mathrm{wait}", "\\text{µmol/L}", "min", xticks=range(0, 9, 2), yticks=(0, 20, 40, 60), over=0.25)
    f.curve(wait, 0, 8, color=BACK)
    for a in (3.6, 7.2):
        c.helper(f(a, 0), f(a, wait(a)))
        c.helper(f(0, wait(a)), f(a, wait(a)))
        c.point(f(a, wait(a)), color=BACK, r=2.4)
        c.text(f(a, wait(a)), f"{wait(a):.0f}", pos="above left", gap=3, color=BACK, tick=True)
