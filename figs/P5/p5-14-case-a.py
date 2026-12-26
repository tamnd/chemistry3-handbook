"""P5, Chapter 14, fig:unk-case-a. The two witnesses of bottle A."""

from _p5_14 import BLUE, BROWN, FULL, RED, figure, lines, mark, page, say, says, strip

H = 2.6


@figure("p5-14-case-a", size=(FULL, H), kind="graph",
        alt="The strip of bottle A from 2096 to 2192. Two brackets with ten steps each, from 2099.1 to 2139.4 and from 2154.6 to 2190.0. Between them a hole at 2143, and no deep place in it.")
def draw(c):
    page(c, FULL, H)
    x = strip(c, "co", 2.2, 3.0, 2096, 2192, range(2100, 2191, 10), "A", strips=["1", "2", "3"])
    p = lines("co")
    for a, b, colour in (("P11", "P1", BROWN), ("R2", "R12", BLUE)):
        for q in (a, b):
            mark(c, x(p[q]), 5.75, colour, r=-0.09)
        c.arrow((x(p[a]), 6.02), (x(p[b]), 6.02), color=colour, width=0.9, both=True)
        say(c, (x(p[a]) + x(p[b])) / 2, 6.28, f"ten steps, {p[b] - p[a]:.1f} cm⁻¹", pos="center", color=colour)
    c.arrow((x(2143.3), 1.3), (x(2143.3), 2.0), color=RED, width=1.0)
    say(c, x(2143.3), 1.08, "a hole at 2143, and no needle in it", pos="center", color=RED)
    say(c, 0.1, 0.3, "wavenumber, cm⁻¹", color="mutedtext")
    says(c, 13.3, 0.3, "measured")
