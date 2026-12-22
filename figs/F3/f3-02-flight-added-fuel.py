"""F3, Chapter 2, fig:usi-flight-added-fuel. Litres asked for in Montreal and litres that were missing, one tile for 1000 L."""

from _f3_02 import ASKED, LATER, MISSING_L, POINT, tint

from chb.figlib import WIDE, figure

assert f"{MISSING_L:.0f}" == "20094" and round(MISSING_L / 1000) == 20 and ASKED == 5000


@figure("f3-02-flight-added-fuel", size=(WIDE, 1.5), kind="drawing",
        alt="Two rows of tiles, each tile 1000 litres. The upper row has 5 tiles: asked for, 5000 litres. The lower has 20 tiles in two "
            "lines of ten: missing, about 20,000 litres.")
def flight_added_fuel(c):
    for y0, n, words, colour in ((1.5, 5, "asked for: 5000 L", LATER), (0, 20, "missing: 20,000 L", POINT)):
        for k in range(n):
            x, y = (k % 10) * 0.8, y0 - (k // 10) * 0.8
            c.polygon([(x, y), (x + 0.68, y), (x + 0.68, y + 0.68), (x, y + 0.68)], color=colour, width=0.8, fill=tint(colour, 0.7))
        c.text((-0.3, y0 + (0.34 if n < 11 else -0.06)), words, pos="left", gap=0, color=colour)
