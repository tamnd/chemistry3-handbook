"""Q2, Chapter 8, fig:sur-check-which-liquid. Four permittivities, and four bars without a name."""
from _q2_08 import FULL, SEA, STRUT, bar, figure, lines, num, page, table

LIQUIDS = (("water", 78.4), ("hexane", 1.9), ("ethanol", 24.3), ("acetic acid", 6.2))


@figure("q2-08-check-which-liquid", size=(FULL, 2.4), kind="graph",
        alt="Left, a table of relative permittivities: water 78.4, hexane 1.9, ethanol 24.3, acetic acid 6.2. Right, four bars A to D from 0 to 100 percent of the largest possible gain. A is 84 percent, B 99, C 47 and D 96. The bars have no names.")
def chart(c):
    page(c, FULL, 2.4)
    table(c, 0.4, 5.1, (2.4, 1.9), [("liquid", r"$\varepsilon_\mathrm{r}$")] + [(n, num(e, 1)) for n, e in LIQUIDS], h=0.7)
    x0, k = 6.4, 6.2
    for t in (0, 50, 100):
        c.segment((x0 + k * t / 100, 1.15), (x0 + k * t / 100, 5.3), color="light" if t else "ink", width=0.7)
        lines(c, x0 + k * t / 100, 0.85, str(t), size="footnotesize")
    share = {n: 100 * (1 - 1 / e) for n, e in LIQUIDS}
    for i, n in enumerate(("acetic acid", "water", "hexane", "ethanol")):
        y = 4.65 - i * 0.95
        bar(c, x0, y - 0.28, x0 + k * share[n] / 100, y + 0.28, SEA, k=0.4)
        lines(c, x0 - 0.35, y, "ABCD"[i])
    assert [round(share[n]) for n in ("acetic acid", "water", "hexane", "ethanol")] == [84, 99, 47, 96]
    lines(c, x0 + k / 2, 0.35, "share of the largest gain, percent", size="footnotesize", color="muted")
