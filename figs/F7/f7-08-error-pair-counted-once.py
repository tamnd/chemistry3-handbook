"""F7, Chapter 8, fig:wig-error-pair. 2A1 + 2E of ammonia, read as four vibrations and as six."""

from _f7 import RIGHT, WRONG, page, row
from _f7_08 import AMMONIA, DARK, ROWS, counted, cross, hook, square, tint

from chb.figlib import FULL, figure


@figure("f7-08-error-pair-counted-once", size=(FULL, 1.8), kind="drawing",
        alt="The four letters A1, A1, E, E twice. Above, with a cross, each letter has one box, and the sum is 4. Below, with a hook, each A1 has one box and each E has two boxes, and the sum is 6, as many as 3 N minus 6.")
def twice(c):
    page(c, FULL, 1.8)
    letters = [r for r, n in counted("C3v", AMMONIA)["rows"][3].items() for _ in range(n)]
    for y, color, right in ((3.2, WRONG, False), (1.2, RIGHT, True)):
        (hook if right else cross)(c, (0.6, y))
        total, x = 0, 1.7
        for j, r in enumerate(letters):
            if j:
                c.label((x - 0.35, y), "+", pos="center")
            c.label((x + 0.25, y), row(r), pos="center")
            many = ROWS["C3v"][r][0] if right else 1
            total += many
            for k in range(many):
                square(c, (x + 0.65 + 0.45 * k, y - 0.2), (x + 1.02 + 0.45 * k, y + 0.2), color=DARK, fill=tint(color, 0.6), width=0.8)
            x += 2.35
        c.label((11.0, y), f"= {total}", pos="right", gap=0, color=color)
        c.label((12.0, y), r"= 3N - 6" if right else r"\neq 3N - 6", pos="right", gap=0, size="small")
        assert total == (6 if right else 4)
