"""S1, Back matter, fig:s1-ten-things. The sheet of Mai for the ten things: two rows are done, and the third is empty."""

from _s1 import CM, INK, STRUT, WORD, Art, box, page, thing
from _s1_00 import lines

from chb.figlib import FULL, figure

COLOURS = "real"
ROWS = (("boot", "rubber", "it stretches", ("waterproof", "it bends")), ("spoon", "wood", "it has lines", ("hard", "stiff")))


@figure("s1-99-ten-things", size=(FULL, 2.8), kind="drawing",
        alt="A sheet with three rows. Row 1 has a drawing of a boot and the words boot, rubber, it stretches, waterproof, it bends. Row 2 has a drawing of a spoon and the words spoon, wood, "
            "it has lines, hard, stiff. Row 3 has an empty box for a drawing and empty lines.")
def ten_things(c):
    page(c, FULL, 2.8)
    a, h = Art(c), (CM * 2.8 - 0.1) / 3
    a.shape(box(0.05, 0.05, 13.4, CM * 2.8 - 0.05, 0.1), "#FFFFFF", INK, 1.4)
    for k in range(3):
        y = 0.05 + h * (2 - k)
        if k:
            a.stroke([(0.05, y + h), (13.4, y + h)], "#C9B99C", 1.4, soft=False)
        a.shape(box(0.3, y + 0.2, 2.9, y + h - 0.2, 0.1), "#FFF6E3", "#C9B99C", 1.1)
        ys = (y + 1.45, y + 0.5)
        for x0, x1 in ((3.2, 5.5), (5.8, 9.4), (9.7, 13.1)):
            if x0 == 5.8:
                lines(a, x0, x1, (y + 0.95,))
            else:
                lines(a, x0, x1, ys)
        if k < 2:
            name, made, clue, why = ROWS[k]
            for x, q, w in ((3.3, ys[0], name), (3.3, ys[1], made), (5.9, y + 0.95, clue), (9.8, ys[0], why[0]), (9.8, ys[1], why[1])):
                c.text((x, q + 0.27), STRUT + w, pos="right", size=WORD, color="#264A78")
    thing(Art(c, (1.45, 0.05 + 2 * h + 0.4), 0.68), "boot", "rubber")
    thing(Art(c, (0.75, 0.05 + h + 0.55), 0.78, turn=-55), "spoon", "wood")
