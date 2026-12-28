"""M2, Chapter 14, fig:flp-speed. How long some changes take, on a line of powers of ten. Three estimates and three reports."""

from _m2_14 import BAD, COLD, FULL, HOT, figure, math, page, pl, say

YEAR = 3.156e7
SOUND = 5000                                                             # m/s, a round number for hard solids
ROWS = (("a grain of zirconia, 1 µm: sound", 1e-6 / SOUND, None, COLD), ("a grain of quartz, 1 mm: sound", 1e-3 / SOUND, None, COLD),
        ("the same grain: heat", 0.3, None, COLD), ("tin with a seed, \N{MINUS SIGN}20 °C", 3 * 7 * 86400, 8 * 7 * 86400, HOT),
        ("pure tin without a seed", 1.5 * YEAR, None, HOT), ("a diamond", 1e9 * YEAR, 3.5e9 * YEAR, BAD))
MARKS = ((1e-9, "ns"), (1e-6, "µs"), (1e-3, "ms"), (1, "1 s"), (3600, "1 h"), (YEAR, "1 year"), (1e6 * YEAR, r"$10^6$ years"))


@figure("m2-14-fast-and-slow", size=(FULL, 2.9), kind="graph",
        alt="A line of times from a tenth of a nanosecond to ten to the ten years. Sound through a small grain of zirconia needs less than a nanosecond, through a grain of quartz of one millimetre "
            "less than a microsecond, heat into this grain about a third of a second. Tin with a seed needs weeks, pure tin more than a year, and diamonds have waited for more than a billion years.")
def speed(c):
    page(c, FULL, 2.9)
    f = pl.Frame(c, (-10, 18), (0, 6), box=(6.1, 1.25, 13.0, 6.5))
    for t, name in MARKS:
        x = f(math.log10(t), 0)[0]
        c.segment((x, 1.25), (x, 6.5), color="muted", width=0.6, dash="dashed")
        say(c, x, 0.85, name)
    c.path([(6.0, 1.25), (13.2, 1.25)], color="ink", width=0.9, arrow="->")
    say(c, 9.5, 0.3, "time")
    for j, (name, a, b, ink) in enumerate(ROWS):
        y = f(0, 5.5 - j)[1]
        say(c, 5.9, y, name, pos="left")
        p = f(math.log10(a), 0)[0]
        if b:
            q = f(math.log10(b), 0)[0]
            c.segment((p, y), (max(q, p + 0.02), y), color=ink, width=6)
        c.point((p, y), color=ink, r=3.6)
        if b:
            c.point((q, y), color=ink, r=3.6)
