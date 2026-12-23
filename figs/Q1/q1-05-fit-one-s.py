"""Q1, Chapter 5, fig:hat-fit-one-s. The terms of eq:hat-three-terms against the distance, for the right length and for one that is too long."""

from _q1_05 import A0, HBAR2, INK, KINETIC, MOST, POTENTIAL, PULL, RY, TOTAL, frame, np, page, text

from chb.figlib import figure

H = 2.75
LOW, HIGH = -80, 70


def motion(r, a):
    """The energy of motion at the distance r for exp(-r/a), in eV: from the bend of u divided by u."""
    return 1e6 * HBAR2 * (2 / (a * r) - 1 / a ** 2)


def pull(r):
    return -1000 * PULL / r


for _r, _k in ((20, 72.00), (53, 27.17), (100, 14.40), (300, 4.80)):
    assert abs(motion(_r, A0) + RY - _k) < 0.01 and abs(motion(_r, A0) + pull(_r) + RY) < 0.003


@figure("q1-05-fit-one-s", size=(MOST, H), kind="graph",
        alt="Two graphs of energy against the distance from 0 to 250 picometres. Left, for the right length: the energy of motion runs up toward the nucleus, the pull runs down, and their sum is a flat line at minus 13.6 electronvolts. Right, "
            "for a length of 80 picometres: the sum is bent and falls toward the nucleus.")
def sums(c):
    page(c, MOST, H)
    for k, (a, words) in enumerate(((A0, r"$a = a_0 = 53$ pm"), (80.0, r"$a = 80$ pm"))):
        x = 1.05 + 5.7 * k
        f = frame(c, (0, 250), (LOW, HIGH), (x, 0.95, x + 4.6, 5.8))
        f.axes("r" if k else "", r"\mathrm{energy}" if k == 0 else "", "pm", "eV", xticks=(0, 100, 200), yticks=(-50, 0, 50), over=(0.2, 0.3))
        c.segment(f(0, 0), f(250, 0), color=INK, width=0.6)
        rs = np.arange(12, 251, 1)
        for g, col, dash, w in ((lambda r: motion(r, a), KINETIC, "dotted", 1.6), (pull, POTENTIAL, "dashed", 1.5), (lambda r: motion(r, a) + pull(r), TOTAL, "solid", 2.1)):
            c.path([f(r, g(r)) for r in rs if LOW < g(r) < HIGH], color=col, width=w, dash=dash)
        text(c, *f(150, 60), words, INK)
        if k == 0:
            text(c, *f(60, 32), "motion", KINETIC, "right", gap=0)
            text(c, *f(60, -45), "pull", POTENTIAL, "right", gap=0)
            text(c, *f(125, -20), "sum: $-13.6$ eV", TOTAL, "right", gap=0)
        else:
            text(c, *f(60, -45), "sum: not flat", TOTAL, "right", gap=0)
