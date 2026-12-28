"""Q2, Chapter 8, fig:sur-charge-a-ball. The work of each of ten portions of charge, in empty space and in a liquid."""
from _q2_08 import FULL, INK, MINUS, PAIR, SEA, bar, card, figure, frame, ion, lines, num, page, sea, tint


@figure("q2-08-charge-a-ball", size=(FULL, 3.2), kind="graph",
        alt="Left, a ball with a few minus signs on its wall and one more portion that comes from outside, against a push. Right, ten bars for ten portions. The first is zero and each next one is higher by the same step, up to 69 kJ/mol for the last. Low blue bars before them show the same portions in a liquid with a relative permittivity of 5.")
def chart(c):
    page(c, FULL, 3.2)
    p = (2.0, 4.3)
    c.circle(p, 1.05, color="ink", fill="white", width=1.2)
    for a, b in ((-0.6, 0.45), (0.1, 0.75), (0.65, 0.2), (0.3, -0.55), (-0.5, -0.4)):
        q = (p[0] + a, p[1] + b)
        c.segment((q[0] - 0.09, q[1]), (q[0] + 0.09, q[1]), color=MINUS, width=1.3)
    q = (4.3, 5.6)
    c.circle(q, 0.17, color=MINUS, fill=tint(MINUS, 0.7), width=0.9)
    c.segment((q[0] - 0.08, q[1]), (q[0] + 0.08, q[1]), color=INK, width=1.1)
    c.arrow((4.05, 5.45), (3.1, 4.95), color=INK, width=1.2)
    c.arrow((4.5, 5.75), (5.2, 6.15), color=MINUS, width=1.6)
    lines(c, 3.5, 6.75, "the push of those", "that are there", color=MINUS, size="footnotesize", step=0.36)
    lines(c, 2.0, 2.6, "ball of 181 pm")
    lines(c, 2.0, 1.9, "one portion:", "a tenth of the charge", size="footnotesize", color="muted", step=0.4)
    f = frame(c, (0, 10), (0, 80), (6.9, 1.35, 13.2, 6.9))
    f.axes("", "", xticks=[i + 0.5 for i in range(10)], xticklabels=[str(i + 1) for i in range(10)], yticks=(0, 20, 40, 60, 80), over=0)
    work = [PAIR / 181 * 0.1 * i / 10 for i in range(10)]
    assert abs(sum(work) - 0.45 * PAIR / 181) < 1e-6 and abs(work[-1] - 69.1) < 0.05
    for i, w in enumerate(work):
        if i:
            bar(c, *f(i + 0.14, 0), *f(i + 0.86, w), INK, k=0.75)
            bar(c, *f(i + 0.14, 0), *f(i + 0.86, w / 5), SEA, k=0.35)
    lines(c, 10.05, 0.45, "number of the portion")
    lines(c, 6.9, 7.45, "work for the portion, kJ/mol", pos="right", size="footnotesize", color="muted")
    lines(c, 7.25, 6.2, "empty space", pos="right")
    lines(c, 7.25, 5.65, r"liquid with $\varepsilon_\mathrm{r} = 5$", pos="right", color="#1D4ED8")
