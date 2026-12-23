"""Q1, Chapter 10, fig:ion-both-curves. Both states of the ion along the distance, exact and with two unchanged functions."""

from _q1_10 import FULL, GREY, INK, ION, MINUS, PLUS, curve, exact, figure, frame, level_axis, line, page, text, upright

H = 3.3
LOW, UP = curve(0, 0), curve(0, 1)
assert [round(exact(2.0, s)[0], 4) for s in (0, 1)] == [-0.6026, -0.1675] and round(exact(2.0, 1)[0] - exact(2.0)[0], 3) == 0.435
assert all(ION.two(r, 1.0, 1 - 2 * s)[0] > exact(r, s)[0] for s in (0, 1) for r in (1.0, 2.0, 3.0, 5.0, 7.0))


@figure("q1-10-curve-that-only-rises", size=(FULL, H), kind="graph",
        alt="Energy against distance. The lower pair of curves has a valley: the exact full one at 2.0 bohr is deeper than the dashed one at 2.5 bohr. The upper pair falls all the way from the left to the right without a valley. All four curves end at minus 0.5 hartree. An arrow at 2 bohr goes up from the lower to the upper curve, with the words light of 105 nanometres.")
def both(c):
    page(c, FULL, H)
    f = frame(c, (0.8, 8), (-0.65, 0.2), (1.6, 0.95, 12.7, 7.6))
    upright(c, f, (-0.6, -0.4, -0.2, 0, 0.2), name="E")
    level_axis(c, f, range(1, 8))
    c.segment(f(0.8, -0.5), f(8, -0.5), color=GREY, width=0.8, dash="dotted")
    for s, g, col in ((0, LOW, PLUS), (1, UP, MINUS)):
        line(c, f, lambda x, s=s: ION.two(x, 1.0, 1 - 2 * s)[0], 0.8, 8, col, 1.1, "dashed", 260)
        line(c, f, g, 0.8, 8, col, 2.0, n=260)
    c.arrow(f(2, -0.595), f(2, -0.177), color=INK, width=1.0)
    text(c, *f(2.0, -0.45), "light of 105 nm", pos="right", gap=5)
    text(c, *f(3.0, -0.35), "upper state: no valley", MINUS, "above right", gap=6)
    text(c, *f(2.9, -0.625), "lower state", PLUS, "right", gap=0)
    text(c, *f(7.9, -0.485), "atom and far proton", GREY, "above left", gap=5)
    text(c, *f(5.2, 0.12), "full: exact", pos="right", gap=0)
    text(c, *f(5.2, 0.06), "dashed: two unchanged functions", pos="right", gap=0)
