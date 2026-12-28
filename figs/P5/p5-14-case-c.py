"""P5, Chapter 14, fig:unk-case-c. The needle of bottle C, and the teeth of its second band."""

from _p5_14 import BLUE, FULL, RED, figure, lines, mark, page, say, says, strip

H = 3.3


@figure("p5-14-case-c", size=(FULL, H), kind="graph",
        alt="Above, the strip of bottle C from 634 to 703 with one deep place at 668 and fine teeth on both sides. Below, sticks from 2309 to 2370, the lines of the second band, about 1.6 apart, with a hole at 2349.")
def draw(c):
    page(c, FULL, H)
    x = strip(c, "co2", 5.0, 2.4, 633.5, 703.5, range(640, 701, 10), "C")
    mark(c, x(668), 7.6, RED, r=-0.1)
    say(c, x(668), 8.1, "668", pos="center", color=RED)
    x = strip(c, "", 1.35, 2.0, 2307, 2371, range(2310, 2371, 10), "", trace=[])
    for p in lines("co2").values():
        c.segment((x(p), 1.35), (x(p), 2.75), color=BLUE, width=1.1)
    say(c, x(2348.8), 3.05, "hole at 2349", pos="center", color=RED)
    say(c, x(2320), 3.05, "teeth 1.6 to 2.1 apart", pos="center", color=BLUE)
    say(c, x(2363), 3.05, "1.5 to 1.2 apart", pos="center", color=BLUE)
    say(c, 0.1, 0.35, "wavenumber, cm⁻¹", color="mutedtext")
    says(c, 13.3, 0.35, "measured above; calculated places below, from the report")
