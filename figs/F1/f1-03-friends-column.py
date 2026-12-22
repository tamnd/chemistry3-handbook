"""F1, Chapter 3, fig:bal-friends-column. The two sums of the enzyme for the four numbers of the example."""

from _f1_03 import BLUE, GREEN, RED, VIOLET

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

E, S, ES, P = 0.40, 2.10, 0.60, 2.90
BARS = (((("E", E, BLUE), ("ES", ES, VIOLET)), 1.00), ((("S", S, RED), ("ES", ES, VIOLET), ("P", P, GREEN)), 5.00))
assert abs(E + ES - 1.00) < 1e-9 and f"{S + ES + P:.2f}" == "5.60" and f"{5 - S - ES:.2f}" == "2.30"


@figure("f1-03-friends-column", size=(FULL, 1.95), kind="graph",
        alt="Two bars of parts put end to end. The enzyme, 0.40 and 0.60, ends at its total 1.00. The molecule, 2.10, 0.60 and 2.90, ends at 5.60, and that is "
            "0.60 past its total 5.00.")
def friends_column(c):
    f = pl.Frame(c, (0, 6), (0, 2), box=(0, 0, 15.6, 4.2))
    for x in range(0, 6):
        c.segment(f(x, 0), f(x, 2), color="light", width=0.7)
        c.label(f(x, 0), str(x), pos="below", gap=4)
    for i, (parts, total) in enumerate(BARS):
        x, y = 0.0, 1.5 - i
        for name, v, col in parts:
            lo, hi = f(x, y - 0.27), f(x + v, y + 0.27)
            c.polygon([lo, (hi[0], lo[1]), hi, (lo[0], hi[1])], fill=tint(col, 0.65), color=col, width=1.0)
            c.text(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2), f"{name} {v:.2f}" if v > 1 else name, pos="center")
            x += v
        c.segment(f(total, y - 0.45), f(total, y + 0.45), color="ink", width=1.6)
        c.text(f(total, y + 0.45), f"at the start {total:.2f}", pos="above right" if i == 0 else "above left", gap=1)
    c.text(f(1.08, 1.5), "fits", pos="right", gap=0, color=GREEN)
    c.text((-0.4, f(0, 1.5)[1]), "enzyme", pos="left", gap=0)
    c.text((-0.4, f(0, 0.5)[1]), "molecule", pos="left", gap=0)
    c.text((f(5.66, 0)[0], f(0, 0.5)[1]), "0.60 too", pos="right", gap=0, color=RED)
    c.text((f(5.66, 0)[0], f(0, 0.5)[1] - 0.6), "much", pos="right", gap=0, color=RED)
    c.text(f(3, 0), "micromole per litre", pos="below", gap=20)
    c.view(-2.7, 17.3, -1.4, 4.8)
