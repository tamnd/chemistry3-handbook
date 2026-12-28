"""M3, Chapter 11, Section 11.4. Check question: three films against the number of rounds."""

# names
from _m3 import CERAMIC, line, page, plot, ring, says, words

from chb.figlib import FULL, figure
# end

H = 2.6


@figure("m3-11-check-count-the-layers", size=(FULL, H), kind="graph",
        alt="A graph with the number of rounds from 0 to 200 and the thickness from 0 to 40 nm. Line P climbs from zero to 20 nm. Line Q stays at zero until 40 rounds and then climbs like P to 16 nm. Line R climbs twice as steeply to 40 nm.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (2.2, 1.45, 11.4, 5.4), (0, 200), (0, 40), (0, 40, 80, 120, 160, 200), (0, 10, 20, 30, 40), "rounds", "thickness, nm", grid=True)
    films = (("P", lambda n: 0.1 * n, "#0F6868", "solid"), ("Q", lambda n: max(0.0, 0.1 * (n - 40)), CERAMIC, "dashed"), ("R", lambda n: 0.2 * n, "#7C3AED", "solid"))
    for name, f, colour, dash in films:
        line(c, at, [(0, 0), (40, f(40)), (200, f(200))], colour=colour, dash=dash)
        for n in (40, 80, 120, 160, 200):
            ring(c, *at(n, f(n)), colour=colour)
        x, y = at(200, f(200))
        words(c, x + 0.3, y, r"\textbf{" + name + "}", pos="right", gap=0)
    says(c, 13.35, 0.3, "invented")
