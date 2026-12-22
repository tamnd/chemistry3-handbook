"""F3, Chapter 5, fig:bud-squares-that-add. The five lines as squares, and the square of the total."""

from _f3_05 import BUDGET, MEAN, READ, SPREAD, TOTAL

from chb.figlib import FULL, figure, tint


@figure("f3-05-squares-that-add", size=(FULL * 0.95, 2.1), kind="drawing",
        alt="Five squares stand on one line, joined by plus signs: marks with the side 2.31, scale 1.15, hand 0.43, steps 0.08 and "
            "temperature 0.04; the last two are dots. After an equals sign stands the square of the total, with the side 2.62.")
def squares_that_add(c):
    x = 0.0
    items = list(BUDGET.items()) + [("together", TOTAL)]
    for i, (name, u) in enumerate(items):
        colour = SPREAD if name == "together" else MEAN if name == "marks" else READ
        room = max(u, 1.05 if name != "temperature" else 1.55)
        a = x + (room - u) / 2
        c.polygon([(a, 0), (a + u, 0), (a + u, u), (a, u)], color=colour, width=0.9, fill=tint(colour, 0.65))
        if u > 1:
            c.text((a + u / 2, u / 2), f"{u:.2f}", color=colour)
        else:
            c.text((a + u / 2, u + 0.28), f"{u:.2f}", color=colour)
        c.text((x + room / 2, -0.35), name)
        x += room
        if i < 5:
            c.text((x + 0.32, 0.55), "=" if i == 4 else "+")
            x += 0.64
