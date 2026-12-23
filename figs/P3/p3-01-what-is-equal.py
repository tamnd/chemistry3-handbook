"""P3, Chapter 1, fig:zer-what-is-equal. The two portions of water at the end: four quantities, and one that is equal."""

from _p3 import STRUT, page, tint
from _p3_01 import COLD, GREY, WARM

from chb.figlib import FULL, figure

W, H = FULL, 2.7
C = 4.18
assert round(100 * C * 30 / 1000, 1) == 12.5 and round(200 * C * 30 / 1000) == 25


@figure("p3-01-what-is-equal", size=(W, H), kind="drawing",
        alt="Two portions of water at the end, side by side, with a table below. Mass: 100 and 200 grams. Volume: 0.10 and 0.20 litres. Heat to bring them from 0 to 30 degrees: 12.5 and 25 "
            "kilojoules. Temperature: 30 degrees Celsius on both sides, in a frame. Only this row has an equals sign.")
def equal(c):
    page(c, W, H)
    left, right = 7.0, 11.0
    for x, w, colour in ((left, 1.0, WARM), (right, 2.0, COLD)):
        c.polygon([(x - w / 2, 5.15), (x + w / 2, 5.15), (x + w / 2, 6.5), (x - w / 2, 6.5)], fill=tint(colour, 0.75), color=colour, width=0.9)
    c.text((left, 4.72), STRUT + "was warm", color=WARM)
    c.text((right, 4.72), STRUT + "was cold", color=COLD)
    rows = (("mass", "100 g", "200 g"), ("volume", "0.10 L", "0.20 L"), ("heat to bring it from 0 to 30 °C", "12.5 kJ", "25 kJ"), ("temperature", "30 °C", "30 °C"))
    for i, (name, a, b) in enumerate(rows):
        y = 3.95 - 0.95 * i
        same = a == b
        if same:
            c.rounded_rect(0.1, y - 0.42, 13.36, y + 0.42, 0.12, color="ink", width=1.4, fill=tint(GREY, 0.88))
        elif i:
            c.segment((0.1, y + 0.475), (13.36, y + 0.475), color="light", width=0.5)
        c.text((0.3, y), STRUT + name, pos="right", gap=0)
        c.text((left, y), STRUT + a)
        c.text((right, y), STRUT + b)
        c.label(((left + right) / 2, y), "=" if same else r"\neq", pos="center", color="ink" if same else "muted")
