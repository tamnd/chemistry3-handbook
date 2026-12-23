"""A1, Chapter 5, fig:abt-crowds. Four moments of the titration of ammonia with a strong acid, not in order."""

from _a1_05 import STRUT, acid, hydroxide, ion, page, places

from chb.figlib import FULL, figure

CROWDS = (("A", 5, 0), ("B", 0, 2), ("C", 10, 0), ("D", 0, 0))      # name, ammonia of ten, oxonium ions


@figure("a1-05-problem-four-crowds", size=(FULL, 1.75), aspect="auto", kind="particles",
        alt="Four boxes with ten circles each. In A five are full and five open. In B all are open, with two dark dots. In C all are full. In D all are open and there are no dots.")
def crowds(c):
    page(c, FULL, 1.75)
    for k, (name, full, free) in enumerate(CROWDS):
        x = 0.1 + 3.35 * k
        c.rounded_rect(x, 0.15, x + 3.1, 3.55, 0.1, color="#9AA3AF", width=0.8)
        for i, q in enumerate(places(10 + free, (x + 0.1, 0.25, x + 3.0, 3.45), 0.27, seed=60 + k)):
            if i < free:
                hydroxide(c, q, 0.12)
            elif i < free + full:
                acid(c, q, 0.24)
            else:
                ion(c, q, 0.24)
        c.text((x + 1.55, 3.95), STRUT + name)
