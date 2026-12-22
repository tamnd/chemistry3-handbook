"""F1, Chapter 3, fig:bal-one-change. The four numbers of the propane flame as changes: down for what goes in, up for what comes out."""

from _f1_03 import BLUE, FLAME, GREEN, CHO, check

from chb.figlib import figure, tint
from chb.figlib import physics as pl

NU = check(FLAME, (-1, -5, 3, 4), CHO)


@figure("f1-03-one-change", size=(4.55, 2.35), kind="graph",
        alt="Four bars on a zero line. Propane goes down by 1 and oxygen down by 5. Carbon dioxide goes up by 3 and water up by 4.")
def one_change(c):
    f = pl.Frame(c, (0, 4), (-5.6, 4.6), box=(0, 0, 11, 6.6))
    for y in (-4, -2, 2, 4):
        c.segment(f(0, y), f(4, y), color="light", width=0.7)
    for y in (-4, -2, 0, 2, 4):
        c.label(f(0, y), f"{y:+d}" if y else "0", pos="left", gap=5)
    names = (r"\mathrm{C_3H_8}", r"\mathrm{O_2}", r"\mathrm{CO_2}", r"\mathrm{H_2O}")
    for j, (n, name) in enumerate(zip(NU, names, strict=True)):
        col = BLUE if n < 0 else GREEN
        lo, hi = f(j + 0.28, min(n, 0)), f(j + 0.72, max(n, 0))
        c.polygon([lo, (hi[0], lo[1]), hi, (lo[0], hi[1])], fill=tint(col, 0.45), color=col, width=1.1)
        c.label(f(j + 0.5, n / 2), f"{n:+d}", pos="center")
        c.label(f(j + 0.5, 0), name, pos="above" if n < 0 else "below", gap=5)
    c.segment(f(0, 0), f(4, 0), color="ink", width=1.3)
    c.text((-0.9, 7.1), "change of the count", pos="right", gap=0)
    c.view(-1.2, 11.3, -0.2, 7.5)
