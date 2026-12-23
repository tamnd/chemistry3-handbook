"""P4, Chapter 13, fig:jum-walk-along-the-ruler. Which method reaches which time."""

from _p4_13 import FORWARD, FULL, HIDDEN, LIGHT, PUSH, USED, lines, page, tint

from chb.figlib import figure

BARS = (("hand and clock", 0.5, 6, FORWARD), ("stopped flow", -3, 2, USED), ("jump", -6.5, 0, PUSH), ("two flashes of a lamp", -5, 0, HIDDEN),
        ("two flashes and a mirror", -14, -9, LIGHT))


@figure("p4-13-walk-along-the-ruler", size=(FULL, 2.75), kind="graph",
        alt="Five bars over an axis of times in powers of ten, from 10 femtoseconds to 10 days. The hand reaches from some seconds up. The stopped flow begins at "
            "1 millisecond, the jump below 1 microsecond, two flashes of a lamp at 10 microseconds. Two flashes and a mirror reach from 10 femtoseconds to "
            "1 nanosecond.")
def walk(c):
    page(c, FULL, 2.75)
    x = lambda e: 0.5 + 0.6 * (e + 14)
    y0 = 0.95
    for e in range(-14, 7):
        if e % 3 == 0:
            c.segment((x(e), y0), (x(e), 6.4), color="light", width=0.6)
        c.segment((x(e), y0), (x(e), y0 + 0.1), width=0.8)
    c.path([(x(-14), y0), (x(6) + 0.45, y0)], arrow="->", width=0.9)
    for e, words in ((-12, "1 ps"), (-9, "1 ns"), (-6, "1 µs"), (-3, "1 ms"), (0, "1 s"), (3, "17 min"), (6, "12 days")):
        c.text((min(x(e), 12.8), y0 - 0.35), words, pos="center", size="footnotesize", tick=True)
    c.text((0.5, 0.12), "time, each mark is a factor of ten", pos="right", gap=0, color="muted")
    for i, (words, a, b, colour) in enumerate(BARS):
        y = 5.75 - 1.0 * i
        c.rounded_rect(x(a), y - 0.24, x(b), y + 0.24, 0.1, color=colour, fill=tint(colour, 0.65), width=0.9)
        if words.startswith("two flashes and"):
            c.text((x(b) + 0.15, y), words, pos="right", gap=0, color=colour)
        else:
            c.text((x(a) - 0.15, y), words, pos="left", gap=0, color=colour)
