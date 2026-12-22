"""P2, Chapter 2, fig:sol-lab-spread. The colour meter 2000 times in a computer: what the camera does to the answer, and
what the syringe adds."""

from _p2_02 import DYE, MARK, tint
from _p2_02_lab import COARSE, FINE, S_COARSE, S_FINE, SETS

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

assert (round(S_FINE, 2), round(S_COARSE, 2)) == (0.15, 0.19)
STEP, LOW, N = 0.1, 6.15, 17


def bars(values):
    n = [0] * N
    for v in values:
        k = int((v - LOW) // STEP)
        if 0 <= k < N:
            n[k] += 1
    return n


@figure("p2-02-lab-spread", size=(FULL, 2.2), kind="graph",
        alt="Two histograms of 2000 simulated answers for a glass with 7.0 percent. With the error of the camera only, most "
            "answers lie between 6.7 and 7.3. With the error of the syringe too, the heap is lower and wider.")
def lab_spread(c):
    a, b = bars(FINE), bars(COARSE)
    assert sum(b) > 0.99 * SETS
    f = pl.Frame(c, (LOW, LOW + N * STEP), (0, 600), box=(0, 0, 12.0, 4.0))
    f.axes("\\text{answer}", "\\text{sets of 2000}", xunit="\\%", xticks=[6.2, 6.6, 7.0, 7.4, 7.8], yticks=[0, 200, 400, 600],
           xticklabels=["6.2", "6.6", "7.0", "7.4", "7.8"])
    for k, n in enumerate(b):
        p, q = f(LOW + k * STEP, 0), f(LOW + (k + 1) * STEP, n)
        c.path([p, (q[0], p[1]), q, (p[0], q[1])], closed=True, color="ink", width=0.3, fill=tint(DYE, 0.6))
    line = []
    for k, n in enumerate(a):
        line += [f(LOW + k * STEP, n), f(LOW + (k + 1) * STEP, n)]
    c.path(line, color=MARK, width=1.4)
    c.text(f(7.22, 440), "camera only: spread 0.15", pos="right", gap=0, color=MARK)
    c.text(f(7.4, 230), "camera and syringe: spread 0.19", pos="right", gap=0, color=DYE)
