"""P5, Chapter 4, fig:shk-check-bonds. Check question: three bonds with invented stiffnesses, and three lines."""

from _p5 import atom
from _p5_04 import FULL, GREY, SHAKE, SPRING, Frame, across, figure, page, say, says

H = 1.9


@figure("p5-04-check-single-double-triple", size=(FULL, H), kind="drawing",
        alt="Left, three pairs of carbon atoms with one, two and three strokes between them and the stiffnesses 500, 1000 and 1500 newton per metre. Right, a spectrum with three lines, named X, Y and Z, at 1189, 1682 and 2060 per centimetre.")
def draw(c):
    page(c, FULL, H)
    for k, stiff in enumerate((500, 1000, 1500)):
        y = 4.0 - 1.15 * k
        for d in {0: (0,), 1: (-0.09, 0.09), 2: (-0.15, 0, 0.15)}[k]:
            c.segment((0.6, y + d), (1.8, y + d), color=GREY, width=2.0)
        atom(c, 0.6, y, "C")
        atom(c, 1.8, y, "C")
        say(c, 2.4, y, f"{stiff} N/m", size="normalsize")
    f = Frame(c, (800, 2400), (0, 1), (5.4, 1.4, 13.0, 3.9))
    across(c, f, (1000, 1500, 2000), "wavenumber, cm⁻¹")
    for stiff, name in ((1000, "X"), (500, "Y"), (1500, "Z")):
        p = SPRING * (stiff / 6) ** 0.5
        assert round(p) in (1189, 1682, 2060)
        c.segment(f(p, 0), f(p, 0.8), color=SHAKE, width=2.0)
        say(c, *(f(p, 0.8) + (0, 0.3)), name, pos="center", size="normalsize")
    says(c, 4.7, 0.3, "invented stiffnesses")
