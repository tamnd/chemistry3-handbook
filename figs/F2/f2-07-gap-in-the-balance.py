"""F2, Chapter 7, fig:cry-gap. Where a gap in a mass balance comes from."""

from _f2_07 import GOOD, PUSH, STEEL, tint

from chb.figlib import FULL, figure

BOXES = [("sum below 100 \\%", STEEL, ("grains in the paper", "a crust in the bowl", "salt left in the glass", "a spill on the table")),
         ("sum above 100 \\%", PUSH, ("water that is still there", "a wet filter, weighed too", "rust on the clips", "a tare that was forgotten")),
         ("sum looks right", GOOD, ("salt that dried in the sand:", "one line is too high,", "one is too low,", "and the sum hides it"))]


@figure("f2-07-gap-in-the-balance", size=(FULL, 2.1), kind="map",
        alt="Three boxes. Sum below 100 percent: grains in the paper, a crust in the bowl, salt left in the glass, a spill on the table. Sum above 100 percent: water that is still there, a wet "
            "filter weighed too, rust on the clips, a forgotten tare. Sum looks right: salt that dried in the sand, one line too high and one too low.")
def gap(c):
    c.view(0, 20.6, -0.2, 7.6)
    for i, (head, colour, lines) in enumerate(BOXES):
        x = 6.95 * i + 0.1
        c.rounded_rect(x, 0, x + 6.5, 7.2, 0.25, fill=tint(colour, 0.92), color=colour, width=1.0)
        c.text((x + 3.25, 6.35), head, gap=0, color=colour)
        c.segment((x + 0.5, 5.6), (x + 6.0, 5.6), color="muted", width=0.6)
        for k, words in enumerate(lines):
            c.text((x + 0.4, 4.7 - 1.2 * k), words, pos="right", gap=0, size="small")
