"""Q2, Chapter 3, fig:bas-check-stop. Three invented numbers on four rungs, for the check question."""
from _q2_03 import FULL, HF, STRUT, computed, figure, frame, page

ROWS = (("A", (52, 41.5, 40.5, 40.2), (39, 53), (40, 45, 50)), ("B", (30, 24, 20.5, 19), (18, 32), (20, 25, 30)), ("C", (12.0, 12.4, 12.3, 12.3), (5, 19), (5, 10, 15)))


@figure("q2-03-check-where-to-stop", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Three graphs with the rungs D, T, Q and 5 to the right and a number in kJ/mol upwards, with the values at the points. A: 52, 41.5, 40.5, 40.2. B: 30, 24, 20.5, 19. C: 12.0, 12.4, 12.3, 12.3.")
def stop(c):
    page(c, FULL, 2.3)
    for k, (name, v, yr, yt) in enumerate(ROWS):
        f = frame(c, (0.5, 4.6), yr, (0.75 + 4.45 * k, 1.1, 4.4 + 4.45 * k, 4.9))
        f.axes("", "", grid=True, xticks=[1, 2, 3, 4], xticklabels=[r"\mathrm{D}", r"\mathrm{T}", r"\mathrm{Q}", "5"], yticks=list(yt))
        p = [f(i + 1, w) for i, w in enumerate(v)]
        c.path(p, color=HF, width=1.0)
        for q, w in zip(p, v, strict=True):
            computed(c, q, HF, r=2.8)
            c.text(q, STRUT + f"{w:g}" + (".0" if w == 12 else ""), pos="above right" if w in (52, 30, 41.5, 24) else "above", gap=4)
        c.text((2.6 + 4.45 * k, 5.4), STRUT + name + ", kJ/mol")
        c.text((2.6 + 4.45 * k, 0.25), STRUT + "rung")
