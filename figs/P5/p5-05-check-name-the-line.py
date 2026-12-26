"""P5, Chapter 5, fig:hcl-check-name. An invented band with one marked line, for the check question."""

from _p5_05 import FULL, MARKED, Frame, band, base, figure, line, page, says, teeth

H = 2.0


@figure("p5-05-check-name-the-line", size=(FULL, H), kind="spectrum",
        alt="An invented band between 1850 and 2150 waves in a centimetre, two hills of thin lines and a hole at 2000. Above the third line to the right of the hole is an arrow.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (1840, 2150), (0, 1), (0.6, 1.2, 12.8, 4.0))
    lines = band(2000.0, 8.0, 7.8, 298, 2e-4)
    teeth(c, [x for x in lines if 1845 < x[2] < 2145], f, "ink", 1.8, least=0.02)
    one = line(lines, "R", 2)
    c.arrow(f(one[2], one[3]) + (0, 0.75), f(one[2], one[3]) + (0, 0.08), color=MARKED, width=2.0)
    base(c, f, "place, cm⁻¹", range(1850, 2151, 50))
    says(c, 0.6, 0.35, "invented", pos="right")
