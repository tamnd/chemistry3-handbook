"""F7, Chapter 11, fig:oct-up-down. The set t2g with full side clouds below it and with empty ones above it."""

from _f7_11 import MIRROR, TURN, page, shelf, small_row, tie

from chb.figlib import FULL, figure

CASES = (("no side clouds", None, 3.6, 0), ("full side clouds", 1.5, 4.25, 6), ("empty side clouds", 5.9, 2.75, 0))


@figure("f7-11-up-or-down", size=(FULL, 3.2), kind="drawing",
        alt="Three level drawings. The pair eg has the same height in all of them. Without side clouds the set t2g stays where it was. With full side clouds below it, t2g goes up and the gap to eg becomes smaller. With empty side clouds above it, t2g goes down and the gap becomes larger.")
def cases(c):
    page(c, FULL, 3.2)
    eg, own = 5.35, 3.6
    for k, (word, side, up, full) in enumerate(CASES):
        x = 0.35 + 4.5 * k
        c.text((x + 1.95, 7.75), word, size="small")
        shelf(c, x, own, 0.75, many=3, gap=0.07, color=TURN)
        c.label((x + 0.38, own - 0.35), small_row("T2g"), pos="center", size="small", color=TURN)
        shelf(c, x + 1.35, eg, 0.7, many=2, gap=0.1, color=MIRROR)
        c.label((x + 2.15, eg), small_row("Eg"), pos="right", gap=0, size="small", color=MIRROR)
        shelf(c, x + 1.25, up, 1.0, many=3, gap=0.08, color=TURN)
        tie(c, (x + 0.78, own), (x + 1.22, up), color=TURN)
        c.arrow((x + 1.75, up + 0.08), (x + 1.75, eg - 0.08), color="ink", width=1.1, both=True)
        c.text((x + 1.87, (up + eg) / 2), "gap", pos="right", gap=0, size="small")
        if side:
            a = x + 3.0
            shelf(c, a, side, 0.9, many=3, electrons=full, gap=0.08, color="#64748B")
            c.text((a + 0.45, side + (-0.5 if full else 0.4)), "side", size="small", color="mutedtext")
            tie(c, (a - 0.04, side), (x + 2.29, up), color="#64748B")
            other = 1.0 if full else 6.6
            shelf(c, x + 1.25, other, 1.0, many=3, electrons=full, gap=0.08, color="#64748B")
            tie(c, (a - 0.04, side), (x + 2.29, other), color="#64748B")
            tie(c, (x + 0.78, own), (x + 1.22, other), color=TURN)
        if k:
            c.segment((x - 0.3, 0.3), (x - 0.3, 7.4), color="#CBD5E1", width=0.8)
