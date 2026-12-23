"""E1, Chapter 1, fig:soa-ph-of-bars. Where soaps, shampoos and three other things stand on the scale of pH."""

from _e1 import MINUS, PLAIN, page
from _e1_01 import STRUT, tint

from chb.figlib import FILL, figure


@figure("e1-01-ph-of-three-bars", size=(4.77, 1.75), kind="graph",
        alt="A line of pH from 5 to 13. Most shampoos lie between 6 and 7, most soaps between 9 and 10. Marks stand at pure water with 7, baking soda with "
            "8.3 and washing soda with 11.6.")
def ph_of_bars(c):
    page(c, 4.77, 1.75)

    def at(v):
        return 0.5 + 11.1 * (v - 5) / 8

    y = 1.85
    c.arrow((at(5), y), (at(13) + 0.35, y), width=1.2)
    for v in range(5, 14):
        c.segment((at(v), y - 0.09), (at(v), y + 0.09), width=0.9)
        c.text((at(v), y - 0.33), str(v))
    for a, b, words, colour in ((6, 7, "shampoos", PLAIN), (9, 10, "soaps", MINUS)):
        c.path([(at(a), y + 0.18), (at(b), y + 0.18), (at(b), y + 0.75), (at(a), y + 0.75)], closed=True, color=colour, width=0.9, fill=tint(colour, 0.75), layer=FILL)
        c.text(((at(a) + at(b)) / 2, y + 1.05), STRUT + words, color=colour)
    for v, words in ((7, "pure water"), (8.3, "baking soda"), (11.6, "washing soda")):
        c.segment((at(v), y - 0.62 if v == int(v) else y - 0.05), (at(v), 0.98), color="muted", width=0.8)
        c.circle((at(v), y), 0.08, color="ink", fill="white", width=1.0)
        c.text((at(v), 0.72), STRUT + words)
    c.text((0.5, 3.95), STRUT + "pH", pos="right", gap=0)
    c.text((11.95, 3.95), STRUT + "more basic", pos="left", gap=0, color="mutedtext")
    c.arrow((7.0, 3.95), (9.6, 3.95), color="muted", width=0.9)
