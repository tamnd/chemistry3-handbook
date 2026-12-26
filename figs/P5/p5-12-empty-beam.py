"""P5, Chapter 12, fig:ftr-empty. The empty beam in a room with air."""

from _p5_10 import FULL, GREY, INK, TOOL, Graph, W, figure, page, say, says
from _p5_12 import cut, light, signal, spectrum

H, N = 3.0, 8192
RAW = signal(light(False, water=1.0, co2=1.2))
BLUE = "#1D4ED8"


@figure("p5-12-empty-beam", size=(FULL, H), kind="spectrum",
        alt="A broad hill of light from 500 to 4500 wavenumbers. It has thin teeth between 1400 and 1900 and between 3500 and 3900, a deep double cut at 2349 and a narrower cut at 667.")
def draw(c):
    page(c, FULL, H)
    nu, y = spectrum(RAW, N, zeros=2)
    p = cut(nu, y / y.max(), 450, 4600)[::2]
    g = Graph(c, (0.6, 1.1, W - 0.35, 6.2), (450, 4600), (0, 1.12))
    g.area(p, TOOL, 0.85)
    g.line(p, INK, 0.8)
    g.frame((), (1000, 1500, 2000, 2500, 3000, 3500, 4000, 4500), grid=False)
    g.names("wavenumber, cm⁻¹")
    for a, b, words, ink in ((1400, 1900, "water vapour", BLUE), (3500, 3900, "water vapour", BLUE)):
        c.segment((g.x(a), 6.45), (g.x(b), 6.45), color=ink, width=1.6)
        say(c, (g.x(a) + g.x(b)) / 2, 6.9, words, color=ink)
    for v, words in ((667, "667"), (2349, "2349")):
        c.segment((g.x(v), 6.35), (g.x(v), 6.55), color="#B45309", width=1.6)
        say(c, g.x(v), 6.9, "CO$_2$ " + words, color="#B45309")
    say(c, 0.1, 0.32, "light", pos="right", color=GREY)
    says(c, 5.0, 0.32, "calculated")
