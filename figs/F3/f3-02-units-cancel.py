"""F3, Chapter 2, fig:usi-units-cancel. The way from litres to kilograms as tiles. The moving picture is interactive/units-cancel."""

from _f3_02 import GOOD, LATER, ON_BOARD, POINT, tint

from chb.figlib import FULL, figure

INK = {"L": LATER, "lb": POINT, "kg": GOOD}
assert f"{ON_BOARD:.0f}" == "6168"


@figure("f3-02-units-cancel", size=(FULL, 1.45), kind="drawing",
        alt="A line of three factors: 7682 litres, times 1.77 pounds over 1 litre, times 0.4536 kilograms over 1 pound. The two tiles "
            "with litre are crossed out, and the two tiles with pound. Only the tile with kilogram is left, and the result is 6168 "
            "kilograms.")
def units_cancel(c):
    def tile(x, y, number, unit, gone=True):
        c.text((x + 1.6, y), number, pos="left", gap=0)
        a, b = x + 1.75, x + 2.75
        c.rounded_rect(a, y - 0.36, b, y + 0.36, 0.1, color=INK[unit], width=0.9, fill="white" if gone else tint(INK[unit], 0.65))
        c.text(((a + b) / 2, y), unit, pos="center", color=INK[unit])
        if gone:
            c.segment((a - 0.08, y - 0.42), (b + 0.08, y + 0.42), color=INK[unit], width=1.1)

    tile(0, 0.55, "7682", "L")
    c.text((3.5, 0), "×", pos="center")
    for x, top, unit, below, gone in ((4.2, "1.77", "lb", "L", True), (8.5, "0.4536", "kg", "lb", False)):
        c.segment((x - 0.1, 0), (x + 2.9, 0), width=0.9)
        tile(x, 0.55, top, unit, gone)
        tile(x, -0.55, "1", below)
    c.text((7.8, 0), "×", pos="center")
    c.text((12.1, 0), "=", pos="center")
    tile(12.8, 0, "6168", "kg", False)
