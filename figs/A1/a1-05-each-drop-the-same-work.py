"""A1, Chapter 5, fig:abt-same-work. The protons that each of 52 drops takes, and the pH after each drop."""

import math

from _a1_05 import ANALYTE, STRUT, TITRANT, dot, graph, page, tint

from chb.figlib import FULL, figure

START, DROP, V0 = 247.5, 5.0, 25.0                     # µmol, µmol, mL


def ph_after(n):
    """The pH of the red flask after n drops, with the ions of water counted."""
    x = (START - n * DROP) / (V0 + 0.05 * n) * 1e-3    # mol/L of strong acid that is left, or base that is too much
    h = (x + math.sqrt(x * x + 4e-14)) / 2
    return -math.log10(h)


assert [f"{ph_after(n):.2f}" for n in (0, 1, 10, 20, 30, 40, 45, 48, 49, 50, 51)] == [
    "2.00", "2.01", "2.11", "2.25", "2.43", "2.75", "3.08", "3.56", "4.04", "9.96", "10.43"]


@figure("a1-05-each-drop-the-same-work", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Two graphs over the number of drops from 0 to 52. Above, 49 bars of the same height, 5 micromoles, and a half bar for drop 50. Below, the pH stays "
            "between 2 and 4 for 49 drops and jumps to 10 with drop 50.")
def work(c):
    page(c, FULL, 3.0)
    f = graph(c, (0, 53), (0, 6), (1.2, 5.45, 13.0, 6.75), (), (0, 5), x="", y=r"protons that the drop takes, in \textmu mol", grid=False)
    for n in range(1, 52):
        took = min(DROP, max(0.0, START - (n - 1) * DROP))
        assert took == (5.0 if n < 50 else 2.5 if n == 50 else 0.0)
        if took:
            c.polygon([f(n - 0.4, 0), f(n + 0.4, 0), f(n + 0.4, took), f(n - 0.4, took)], fill=tint(TITRANT, 0.45), color=TITRANT, width=0.5)
    g = graph(c, (0, 53), (0, 12), (1.2, 1.1, 13.0, 4.35), range(0, 51, 10), range(0, 13, 2), x="number of drops", y="pH after the drop")
    pts = [g(n, ph_after(n)) for n in range(52)]
    c.path(pts, color=ANALYTE, width=1.4)
    for p in pts:
        dot(c, p, r=0.075)
    c.text(g(48.6, 9.96), STRUT + "drop 50", pos="left", color=ANALYTE)
    c.text(g(48.6, 5.0), STRUT + "drop 49", pos="left", color=ANALYTE)
