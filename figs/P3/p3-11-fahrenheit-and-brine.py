"""P3, Chapter 11, fig:osm-fahrenheit. The two scales of temperature and the lowest point of ice and table salt."""

from _p3_11 import BRINE, ICE, WATER, minus, page, words

from chb.figlib import WIDE, figure


@figure("p3-11-fahrenheit-and-brine", size=(WIDE, 2.2), aspect="auto", kind="graph",
        alt="Two scales one over the other. The upper one is Celsius from minus 25 to 5, the lower one Fahrenheit from minus 10 to 40. Water freezes at 0 degrees Celsius or 32 degrees Fahrenheit. Ice with table salt has its lowest point at minus 21.1 degrees Celsius or minus 6 degrees Fahrenheit. The zero of Fahrenheit is at minus 17.8 degrees Celsius.")
def scales(c):
    page(c, WIDE, 2.2)
    def x(t):
        return 1.0 + (t + 25) * 0.3
    assert round(-21.1 * 1.8 + 32) == -6 and round(-32 / 1.8, 1) == -17.8
    c.segment((x(-25.5), 3.15), (x(5.5), 3.15), color="ink", width=1.2)
    c.segment((x(-25.5), 2.35), (x(5.5), 2.35), color="ink", width=1.2)
    for t in range(-25, 6, 5):
        c.segment((x(t), 3.15), (x(t), 3.3), color="ink", width=0.9)
        if t:
            words(c, x(t), 3.6, minus(t), size="footnotesize")
    for u in range(-10, 41, 10):
        t = (u - 32) / 1.8
        c.segment((x(t), 2.35), (x(t), 2.2), color="ink", width=0.9)
        words(c, x(t), 1.88, minus(u), size="footnotesize")
    words(c, x(6), 3.15, "°C", pos="right")
    words(c, x(6), 2.35, "°F", pos="right")
    for t, col, up, low in ((-21.1, BRINE, "ice and table salt", "−21.1 °C, −6 °F"), (0, ICE, "ice and water", "0 °C, 32 °F")):
        c.segment((x(t), 1.45), (x(t), 4.1), color=col, width=1.6)
        words(c, x(t) if t else x(t), 4.9, up, col)
        words(c, x(t), 4.45, low, col, size="footnotesize")
    c.segment((x(-32 / 1.8), 1.55), (x(-32 / 1.8), 1.15), color="muted", width=0.8)
    words(c, x(-32 / 1.8), 0.75, "the zero of Fahrenheit, −17.8 °C", "mutedtext", size="footnotesize")
