"""Q1, Chapter 6, fig:spi-energy-grows-faster. N electrons without charge in one flat box, with the rule and without it."""

from _q1_06 import INK, KINETIC, MOST, SQUARE, frame, page, text

from chb.figlib import figure

H = 2.6
WITH = [0]
for n in range(1, 11):
    WITH.append(WITH[-1] + ((n + 1) // 2) ** 2)
assert all(WITH[n] == n * (n + 1) * (n + 2) // 12 for n in range(0, 11, 2)) and WITH[4] == 10 and WITH[6] == 28 and WITH[10] == 110


@figure("q1-06-energy-grows-faster", size=(MOST, H), kind="graph",
        alt="The energy over the number of electrons from 1 to 10. Without the rule the dots rise evenly to 10. With the rule they rise faster and faster, to 110.")
def grows(c):
    page(c, MOST, H)
    f = frame(c, (0, 10.6), (0, 118), (1.3, 1.2, 11.6, 5.9))
    f.axes("", "", xticks=range(2, 11, 2), yticks=(0, 50, 100), grid=False)
    text(c, *f(0, 118), "energy in $E_1$", INK, "above right", gap=6)
    text(c, *(f(5.3, 0) - (0, 0.45)), "number of electrons", INK, "below", gap=2)
    for ys, col, d in ((WITH[1:], SQUARE, "solid"), (range(1, 11), KINETIC, "dashed")):
        c.path([f(n, y) for n, y in enumerate(ys, 1)], color=col, width=1.4, dash=d)
        for n, y in enumerate(ys, 1):
            c.point(f(n, y), color=col, r=2.4)
    text(c, *f(8.0, 63), "with the rule", SQUARE, "left", gap=4)
    text(c, *f(8.2, 11), "without the rule", KINETIC, "above", gap=4)
    text(c, *f(10, 110), "110", SQUARE, "left", gap=6)
    text(c, *f(10, 10), "10", KINETIC, "right", gap=5)
