"""F2, Chapter 11, fig:air-flask. The oxygen and the water in one litre of air beside a small batch. The numbers are computed."""

from _f2_11 import GOOD, OXYGEN, WATER, litre, tint

from chb.figlib import FULL, figure

O2, H2O = litre()
BARS = [("oxygen in 1 L of air", O2, OXYGEN, "8.4"), ("water in 1 L of air", H2O, WATER, "0.64"), ("a small batch", 1.0, GOOD, "1")]
for _, n, _, words in BARS:
    assert abs(n - float(words)) < 0.06


@figure("f2-11-how-much-in-a-flask", size=(FULL, 1.7), kind="graph", aspect="auto",
        alt="Three bars on a line from 0 to 9 millimoles: the oxygen in one litre of air, 8.4; the water in it at half humidity, 0.64; a small batch, 1.")
def flask(c):
    c.number_line(0, 9, 1, arrows="", over=0.6)
    for i, (words, n, colour, value) in enumerate(BARS):
        y = 2.75 - 0.95 * i
        c.polygon([(0, y - 0.3), (n, y - 0.3), (n, y + 0.3), (0, y + 0.3)], fill=tint(colour, 0.45), color=colour, width=0.8)
        c.text((-0.15, y), words, pos="left", gap=3)
        c.text((n, y), value, pos="right", gap=4)
    c.text((4.5, -0.25), "millimoles", pos="below", gap=6)
