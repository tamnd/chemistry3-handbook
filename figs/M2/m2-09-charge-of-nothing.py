"""Why an empty sodium place counts as minus one: the crystal with the gap is the perfect crystal and one negative charge more."""

from _m2_defects import *

S = 0.86


@figure("m2-09-charge-of-nothing", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Three pictures as a sum. A layer of nine ions with an empty place for sodium in the middle is equal to the full layer of nine ions plus a single charge of minus one at the same place.")
def nothing(c):
    page(c, FULL, 2.1)
    y = 1.35
    at = layer(c, 1.0, y, 3, 3, S, faults={(1, 1): None})
    layer(c, 5.35, y, 3, 3, S)
    c.segment((4.05 - 0.22, y + S + 0.09), (4.05 + 0.22, y + S + 0.09), width=1.6)
    c.segment((4.05 - 0.22, y + S - 0.09), (4.05 + 0.22, y + S - 0.09), width=1.6)
    c.segment((8.45 - 0.22, y + S), (8.45 + 0.22, y + S), width=1.6)
    c.segment((8.45, y + S - 0.22), (8.45, y + S + 0.22), width=1.6)
    x = 11.2
    for i in range(3):
        for j in range(3):
            if (i, j) != (1, 1):
                p = (x + S * (i - 1), y + S * j)
                c.circle(p, IONS["Na+" if (i + j) % 2 == 0 else "Cl-"][2] * S, color="#D5D9DE", width=0.8)
    c.circle((x, y + S), 0.36 * S, fill=tint(WRONG, 0.75), color=WRONG, width=1.6)
    c.text((x, y + S), r"$-1$", color="ink")
    words(c, 1.0 + S, 0.4, "with an empty place")
    words(c, 5.35 + S, 0.4, "perfect")
    words(c, x, 0.4, "one charge, nothing else")
