"""T3, Chapter 7, fig:cgr-field-to-tonne. One hectare in a hundred squares, and the heaps that 34 of them give."""

from _t3 import FILL, GREY, MASS, heap, page, ruler, says, tint, words
from _t3_07 import STALK, cane, hectares

from chb.figlib import FULL, figure


@figure("t3-07-field-to-tonne", size=(FULL, 3.0), kind="drawing",
        alt="A field of 10 by 10 squares, 34 of them marked. Beside it three heaps with the same square for 0.25 tonnes: 25.6 "
            "tonnes of cane, 3.6 tonnes of sugar and 1 tonne of ethene.")
def views(c):
    page(c, FULL, 3.0)
    h = hectares("cane")
    assert round(100 * h) == 34
    A = 0.52
    for i in range(100):
        x, y = 0.4 + (i % 10) * A, 1.4 + (i // 10) * A
        on = i < 34
        c.polygon([(x, y), (x + A, y), (x + A, y + A), (x, y + A)], fill=tint(STALK, 0.45) if on else tint(STALK, 0.9), color=STALK, width=0.6, layer=FILL)
    words(c, 3.0, 0.95, "one hectare, 100 m by 100 m")
    words(c, 3.0, 6.95, "34 squares for one tonne")
    base = 1.9
    cane_t, sugar_t = 75 * h, 75 * 0.14 * h
    heap(c, 8.0, base, cane_t, 0.25, a=0.25, colour=STALK, hatch=False)
    heap(c, 11.0, base, sugar_t, 0.25, a=0.25, colour=GREY, hatch=False)
    heap(c, 12.6, base, 1, 0.25, a=0.25, colour=MASS, hatch=False)
    words(c, 8.0, 1.35, ["cane", f"{cane_t:.1f} t"], line=0.4)
    words(c, 10.95, 1.35, ["sugar", f"{sugar_t:.1f} t"])
    words(c, 12.55, 1.35, ["ethene", "1 t"])
    ruler(c, 9.7, 6.8, "0.25 t", a=0.25)
    says(c, 13.2, 0.4, "computed with our round numbers")
