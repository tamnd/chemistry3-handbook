"""P5, Chapter 5, fig:hcl-height-lies. One narrow line, seen by a fine and by a coarse machine."""

from _p5_05 import FULL, MARKED, STATE0, Frame, base, figure, gauss_line, math, page, say, says, side

H = 2.5
OWN, WINDOW = 0.1, 1.0


@figure("p5-05-height-lies-area-does-not", size=(FULL, H), kind="spectrum",
        alt="One axis from minus 1.5 to 1.5 waves in a centimetre. A very narrow peak with the height 1 is the line as it is. A low broad hill with the height 0.1 is the same line behind a window of 1. Beside them: the two areas are equal.")
def draw(c):
    page(c, FULL, H)
    wide = math.hypot(OWN, WINDOW)
    low = OWN / wide
    assert f"{low:.1f}" == "0.1"
    f = Frame(c, (-1.6, 1.6), (0, 1), (1.2, 1.25, 12.6, 5.35))
    gauss_line(c, f, [(0, 1.0)], OWN, 1.5, STATE0, 1600)
    gauss_line(c, f, [(0, low)], wide, 1.8, MARKED)
    base(c, f, "distance from the middle, cm⁻¹", (-1.5, -1, -0.5, 0, 0.5, 1, 1.5))
    side(c, f, "height", (0, 0.5, 1))
    say(c, *(f(0.12, 0.85)), "the line as it is,", color=STATE0)
    say(c, *(f(0.12, 0.74)), "width 0.1", color=STATE0)
    say(c, *(f(0.45, 0.34)), "behind a window of 1:", color=MARKED)
    say(c, *(f(0.45, 0.23)), "a tenth of the height", color=MARKED)
    say(c, *(f(-0.3, 0.6)), "the same area", pos="left")
    says(c, 1.2, 0.3, "calculated", pos="right")
