"""F1, Chapter 8, fig:vec-tip-to-tail. Two ways to the second hydrogen of water, and the sum by components."""

from _f1_08 import FIRST, H1, H2, HEAVY, SECOND, SUM, O, nucleus

from chb.figlib import FULL, figure

K = 3.0


@figure("f1-08-tip-to-tail", size=(FULL, 2.2), kind="drawing",
        alt="Left: arrows in a molecule of water. One goes from O to the first H, the next from there to the second H, and a third "
            "one directly from O to the second H. Right: arrow a goes 3 squares to the right and 1 up, arrow b goes 1 to the right "
            "and 2 up, and their sum goes 4 to the right and 3 up.")
def tip_to_tail(c):
    c.fixed = 1.0
    o, h1, h2 = ((K * p[0] + 2.9, K * p[1] + 2.5) for p in (O, H1, H2))
    for p, symbol, side in ((o, "O", "above"), (h1, "H", "left"), (h2, "H", "right")):
        nucleus(c, p, symbol)
        c.label(p, r"\mathrm{" + symbol + "}", pos=side, gap=11)
    c.arrow(o, h1, color=FIRST, width=HEAVY)
    c.arrow(h1, h2, color=SECOND, width=HEAVY)
    c.arrow(o, h2, color=SUM, width=HEAVY)
    c.text((h1[0] + 0.95, 2.25), "first", pos="left", gap=0, color=FIRST)
    c.text(((h1[0] + h2[0]) / 2, h1[1] - 0.12), "then", pos="below", gap=2, color=SECOND)
    c.text((h2[0] - 0.95, 2.25), "directly", pos="right", gap=0, color=SUM)
    x, y, s = 7.6, 0.3, 1.1
    c.grid(x, x + 4 * s, y, y + 3 * s, step=s, color="light")
    a, b = (x + 3 * s, y + s), (x + 4 * s, y + 3 * s)
    c.arrow((x, y), a, color=FIRST, width=HEAVY)
    c.arrow(a, b, color=SECOND, width=HEAVY)
    c.arrow((x, y), b, color=SUM, width=HEAVY)
    c.label((x + 1.95 * s, y + 0.55 * s), r"\mathbf{a} = (3, 1)", pos="below right", gap=2, color=FIRST)
    c.label((x + 3.55 * s, y + 1.9 * s), r"\mathbf{b} = (1, 2)", pos="right", gap=6, color=SECOND)
    c.label((x + 1.75 * s, y + 1.5 * s), r"\mathbf{a} + \mathbf{b} = (4, 3)", pos="above left", gap=0, color=SUM)
