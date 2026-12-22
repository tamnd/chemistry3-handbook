"""F3, Chapter 5, fig:bud-summary-map. The five steps of a budget and the way back."""

from _f3_05 import MEAN, READ, SPREAD

from chb.figlib import FULL, figure, tint

STEP = 5.4
BOXES = (("1. formula", ("density =", "mass / volume")), ("2. list", ("marks, scale,", "hand, steps, °C")), ("3. sizes", ("marks 2.31" + r"\%", "scale 1.15" + r"\%")),
         ("4. total", ("the largest", "line rules: 2.62" + r"\%")), ("5. test", ("known value", "0.998: inside")))


@figure("f3-05-summary-map", size=(FULL, 1.9), kind="drawing",
        alt="Five boxes in a row, joined by arrows: 1, the formula, density is mass over volume; 2, the list, marks, scale, hand, steps, temperature; "
            "3, the sizes, marks 2.31 percent and scale 1.15 percent; 4, the total, where the largest line rules, 2.62 percent; 5, the test, the "
            "known value 0.998 is inside. A long arrow leads from the last box back to the second: work on the largest line, or look for a missing one.")
def summary_map(c):
    for i, (head, words) in enumerate(BOXES):
        x = i * STEP
        colour = MEAN if i == 3 else SPREAD if i == 4 else READ
        c.rounded_rect(x - 2.35, 0, x + 2.35, 3.4, 0.25, color=colour, width=1.0, fill=tint(colour, 0.88))
        c.text((x, 2.75), head, color=colour)
        c.text((x, 1.65), words[0], size="footnotesize")
        c.text((x, 0.8), words[1], size="footnotesize")
        if i:
            c.arrow((x - STEP + 2.4, 1.7), (x - 2.42, 1.7), width=1.0)
    y = -1.3
    c.path([(4 * STEP, 0), (4 * STEP, y), (STEP, y)], color=MEAN, width=1.2)
    c.arrow((STEP, y), (STEP, -0.05), color=MEAN, width=1.2)
    c.text((2.5 * STEP, y - 0.7), "work on the largest line, or look for one that is missing", color=MEAN)
