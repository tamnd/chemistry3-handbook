"""B2, Chapter 10, fig:rsp-ten-protons. The protons for one pair of electrons, counted in two ways."""

from _b2_10 import CHARGES, LIFTED, cross, page, proton, say, wall
from chb.figlib import FULL, figure

H = 2.6


@figure("b2-10-ten-protons", size=(FULL, H), kind="graph",
        alt="A table with five lines. Complex I: four appear outside, four charges cross. Complex III: four appear outside, two charges cross. "
            "Complex IV: two appear outside, four charges cross. Complex II: none and none. All together from NADH: ten and ten. The numbers stand "
            "as small orange plus signs with a figure beside them.")
def draw(c):
    page(c, FULL, H)
    say(c, 5.5, 6.2, r"\textbf{$\mathrm{H^+}$ that appear outside}")
    say(c, 10.5, 6.2, r"\textbf{charges that cross the wall}")
    c.segment((0.3, 5.85), (13.3, 5.85), width=0.9)
    for k, (n, w) in enumerate((("I", "Complex I"), ("III", "Complex III"), ("IV", "Complex IV"), ("II", "Complex II"))):
        y = 5.3 - k * 1.05
        say(c, 0.4, y, w, "right")
        for x, v in ((3.6, LIFTED[n]), (8.6, CHARGES[n])):
            for j in range(v):
                proton(c, x + 0.5 * j, y, 0.19)
            say(c, x + 3.4, y, str(v), "left")
        c.segment((0.3, y - 0.52), (13.3, y - 0.52), color="light", width=0.6)
    y = 0.95
    c.segment((0.3, 1.63), (13.3, 1.63), width=0.9)
    say(c, 0.4, y, r"\textbf{from NADH}", "right")
    say(c, 3.4, y, "I, III and IV", "right")
    say(c, 7.0, y, r"\textbf{10}", "left")
    say(c, 8.4, y, "I, III and IV", "right")
    say(c, 12.0, y, r"\textbf{10}", "left")
