"""P5, Chapter 14, fig:unk-check-sixth. The lines of one bottle in Raman light and its gaps in infrared light."""

from _p5_14 import BROWN, BLUE, FULL, figure, page, say, says

H = 2.2


@figure("p5-14-check-sixth-gas", size=(FULL, H), kind="graph",
        alt="Two rows over one axis from 500 to 3000. Above, Raman light: two lines at 1285 and 1388. Below, infrared light: two gaps at 668 and 2349.")
def draw(c):
    page(c, FULL, H)

    def x(v):
        return 3.0 + 9.8 * (v - 500) / 2500
    say(c, 0.1, 4.2, "Raman light")
    say(c, 0.1, 2.2, "infrared light")
    c.segment((x(500), 3.75), (x(3000), 3.75), width=0.8)
    for v, h in ((1285, 0.75), (1388, 1.05)):
        c.segment((x(v), 3.75), (x(v), 3.75 + h), color=BLUE, width=1.8)
        say(c, x(v) + (-0.12 if v < 1300 else 0.12), 4.35, f"{v}", pos="left" if v < 1300 else "right", color=BLUE)
    a = [(x(500), 2.65)]
    for v, h, w in ((668, 0.6, 40), (2349, 1.05, 45)):
        a += [(x(v - w), 2.65), (x(v), 2.65 - h), (x(v + w), 2.65)]
        say(c, x(v + w) + 0.1, 2.2, f"{v}", color=BROWN)
    c.path(a + [(x(3000), 2.65)], color=BROWN, width=1.4)
    c.arrow((x(500), 1.25), (x(3000) + 0.3, 1.25), width=0.8)
    for t in range(500, 3001, 500):
        c.tick((x(t), 1.25), (0, 1))
        say(c, x(t), 1.0, f"{t}", pos="center", size="footnotesize")
    say(c, 0.1, 0.3, "wavenumber or Raman shift, cm⁻¹", color="mutedtext")
    says(c, 13.3, 0.3, "drawn: places are measured, heights not")
