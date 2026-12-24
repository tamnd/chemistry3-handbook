"""P7, Chapter 6, fig:ent-slow-and-fast. One ampere-hour of a lead cell at three currents."""

from _p7 import STRUT, page
from _p7_06 import CELLS, bar, minus

from chb.figlib import FULL, figure, tint

L, OHM = CELLS["lead"], 0.010
ROWS = [(i, 3.6 * (L.e - OHM * i), 3.6 * (L.tn - L.e + OHM * i)) for i in (1, 10, 50)]
assert [(round(w, 2), round(q, 2)) for _, w, q in ROWS] == [(6.89, -0.19), (6.57, 0.14), (5.13, 1.58)] and round(3.6 * L.tn, 2) == 6.71
X0, K = 1.9, 1.55


@figure("p7-06-slow-and-fast", size=(FULL, 2.3), kind="graph",
        alt="Three horizontal bars for one ampere-hour. At 1 ampere: 6.89 kilojoules of work, and 0.19 of heat are taken from the room. At 10 amperes: 6.57 of work and 0.14 of heat. At 50 amperes: "
            "5.13 of work and 1.58 of heat. The sum is always 6.71.")
def three(c):
    page(c, FULL, 2.3)
    end = X0 + K * 3.6 * L.tn
    for k, (i, w, q) in enumerate(ROWS):
        y = 3.9 - 1.35 * k
        c.text((0.85, y + 0.4), STRUT + f"{i} A")
        bar(c, X0, y, X0 + K * w, y + 0.8, "ink", tint("ink", 0.8))
        c.text((X0 + 3.4, y + 0.4), STRUT + f"work {w:.2f} kJ")
        if q > 0:
            bar(c, X0 + K * w, y, end, y + 0.8, "accent", tint("accent", 0.4))
        if q > 1:
            c.text((X0 + K * (w + q / 2), y + 0.4), STRUT + f"heat {q:.2f}")
        else:
            c.text((max(end, X0 + K * w) + 0.08, y + 0.4), STRUT + minus(q, "+.2f"), pos="right", gap=2, color="accent")
    c.segment((end, 0.85), (end, 5.1), width=0.9, dash="dashed")
    c.text((end, 5.1), STRUT + "6.71 kJ, the heat of the reaction", pos="above left", gap=3)
    c.text((6.7, 0.45), STRUT + "right of the bars: the heat in kJ", color="mutedtext")
