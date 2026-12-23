"""P4, Chapter 13, fig:jum-opening. A ruler of times over 31 powers of ten."""

from _p4_13 import FORWARD, FULL, HIDDEN, LIGHT, UNDER, USED, lines, math, page, tint

from chb.figlib import figure

FIRST, LAST = -14, math.log10(4.5e9 * 365.25 * 86400)
assert round(LAST - FIRST) == 31


@figure("p4-13-opening-ruler-of-times", size=(FULL, 2.3), kind="graph",
        alt="A long ruler with thirty-one steps of a factor of ten. From left to right: a bond opens, light goes 0.3 mm, a proton finds a partner "
            "in water, a stopped flow has its first look, a heart beats, a doctoral thesis takes its time, the age of the Earth. A green band "
            "covers the seven steps from some seconds to a thesis.")
def ruler(c):
    page(c, FULL, 2.3)
    x = lambda e: 0.45 + 0.4 * (e - FIRST)
    y, h = 2.9, 0.62
    c.polygon([(x(FIRST), y), (x(17.3), y), (x(17.3), y + h), (x(FIRST), y + h)], fill="white", width=1.1)
    c.polygon([(x(0.5), y), (x(7.7), y), (x(7.7), y + h), (x(0.5), y + h)], fill=tint(FORWARD, 0.7), color=None, layer=UNDER)
    c.polygon([(x(0.5), y), (x(7.7), y), (x(7.7), y + h), (x(0.5), y + h)], fill=tint(FORWARD, 0.7), color=FORWARD, width=0.8)
    for e in range(FIRST, 18):
        c.segment((x(e), y + h), (x(e), y + h - (0.34 if e % 3 == 0 else 0.18)), width=0.8)
    for e, words in ((-12, "1 ps"), (-9, "1 ns"), (-6, "1 µs"), (-3, "1 ms"), (0, "1 s")):
        c.text((x(e), y - 0.32), words, pos="center", size="footnotesize", tick=True)
    c.text((x(4.1), y - 0.32), "hand and stopwatch", pos="center", color=FORWARD)
    marks = ((-13, HIDDEN, 1, ("a bond", "opens")), (math.log10(36e-6), USED, 1, ("ions in water", "find each other")), (0, "ink", 1, ("a heart", "beats")),
             (8, "ink", 1, ("a doctoral", "thesis")), (LAST, "ink", 1, ("the Earth", "is as old")),
             (-12, LIGHT, 0, ("light goes", "0.3 mm")), (-3, "ink", 0, ("a stopped flow", "has its first look")))
    for e, colour, up, words in marks:
        if up:
            c.segment((x(e), y + h), (x(e), y + h + 0.75), color=colour, width=1.0)
            cx = min(max(x(e), 0.75), 12.55)
            lines(c, cx, y + h + 1.45, *words, color=colour)
        else:
            c.segment((x(e), y - 0.6), (x(e), y - 1.2), color=colour, width=1.0)
            lines(c, max(x(e), 0.95), y - 1.55, *words, color=colour)
    c.text((x(LAST) + 0.1, 0.35), "each step is ten times as long as the step before", pos="left", gap=0, color="muted")
