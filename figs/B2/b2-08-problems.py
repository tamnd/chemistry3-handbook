"""B2, Chapter 8, the figures of the problems: chains with a ring, with an oxygen atom, with one double bond, and two acids at two times."""

from _b2_08 import ELECTRON, FULL, SMALL, SUGAR, bar, chain, figure, page, panel, say
from _b2_plot import Plot


@figure("b2-08-problem-mark", size=(FULL, 1.9), kind="structure",
        alt="Four acids with a benzene ring at the far end. The chain of A has three carbon atoms, that of B four, that of C five and that of D six, each time with the carbon atom of the acid group.")
def mark(c):
    page(c, FULL, 1.9)
    for k, n in enumerate((3, 4, 5, 6)):
        x0, y0 = 0.15 + 6.65 * (k % 2), 2.45 - 2.35 * (k // 2)
        panel(c, x0, y0, x0 + 6.5, y0 + 2.25, "ABCD"[k])
        chain(c, x0 + 4.3 + 0.2 * n / 2, y0 + 1.15, n, b=0.6, ring=True, end="acid", size="")


@figure("b2-08-problem-oxygen", size=(FULL, 1.05), kind="structure",
        alt="Two chains on coenzyme A. In chain A an oxygen atom stands at the place of carbon atom 3, in chain B at the place of carbon atom 4. The other atoms of the chains are carbon.")
def oxygen(c):
    page(c, FULL, 1.05)
    for k, at in enumerate((3, 4)):
        x0 = 0.15 + 6.65 * k
        panel(c, x0, 0.15, x0 + 6.5, 2.5, "AB"[k])
        chain(c, x0 + 4.6, 1.3, 8, b=0.6, oxygen=at, numbers=[m for m in (1, 2, 3, 4, 5) if m != at], size="")


@figure("b2-08-problem-mixed-chain", size=(FULL, 1.75), kind="structure",
        alt="Two chains of 16 carbon atoms on coenzyme A, each with one cis double bond and a bend. In A the double bond begins at carbon atom 9, in B at carbon atom 10.")
def mixed(c):
    page(c, FULL, 1.75)
    for k, at in enumerate((9, 10)):
        x0 = 0.15 + 6.65 * k
        panel(c, x0, 0.15, x0 + 6.5, 4.3, "AB"[k])
        chain(c, x0 + 5.0, (3.0, 1.0)[k], 16, double=at, cis=True, numbers=(1, 3, 5, 7, at))


@figure("b2-08-problem-ratios", size=(FULL, 2.2), kind="graph",
        alt="Bars with invented numbers in millimoles per litre. At time 1 acetoacetate is 0.10 and 3-hydroxybutyrate 0.10. At time 2 acetoacetate is 0.20 and 3-hydroxybutyrate 0.60.")
def ratios(c):
    page(c, FULL, 2.2)
    p = Plot(c, (1.6, 0.95, 9.2, 4.75), (0, 2), (0, 0.7))
    p.axes((), (0, 0.2, 0.4, 0.6), "", "concentration, mmol/L", grid=True)
    for t, two in enumerate(((0.10, 0.10), (0.20, 0.60))):
        for j, v in enumerate(two):
            x = t + 0.3 + 0.4 * j
            a, b = p.at(x - 0.16, 0), p.at(x + 0.16, v)
            bar(c, a, b, (SUGAR, ELECTRON)[j], 0.55 if j else 0.7)
            say(c, (a[0] + b[0]) / 2, b[1] + 0.25, f"{v:.2f}", size=SMALL)
        say(c, p.u(t + 0.5), 0.55, f"time {t + 1}")
    for j, w in enumerate(("acetoacetate", "3-hydroxybutyrate")):
        y = 3.9 - 0.6 * j
        bar(c, (9.75, y - 0.14), (10.05, y + 0.14), (SUGAR, ELECTRON)[j], 0.55 if j else 0.7)
        say(c, 10.2, y, w, "right")
    say(c, 9.75, 1.9, "invented numbers", "right", "mutedtext", SMALL)


