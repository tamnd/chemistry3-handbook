"""P5, Chapter 12, fig:ftr-water. The same liquid with a new and with an old empty beam."""

from _p5_10 import FULL, GREY, INK, SHAKE, Graph, W, figure, page, say, says
from _p5_12 import GRID, absorbance, cut, light, lines_to_curve, signal

H, N = 3.4, 4096
BANDS = lines_to_curve([(2950, 0.0)], 1)
for _place, _height, _width in ((2950, 0.35, 70), (1220, 0.45, 40), (1370, 0.25, 30)):
    BANDS = BANDS + _height / (1 + (2 * (GRID - _place) / _width) ** 2)
SAMPLE = signal(light(False, water=1.0, co2=1.2) * 10 ** -BANDS)
NEW, OLD = signal(light(False, water=1.0, co2=1.2)), signal(light(False, water=0.6, co2=1.5))


@figure("p5-12-water-that-was-not-there-before", size=(FULL, H), kind="spectrum",
        alt="Two spectra of one liquid from 900 to 4100 wavenumbers, each with bands at 1220, 1370 and 2950. The upper one is smooth. The lower one also has thin combs of lines between 1400 and 1900 and between 3500 and 3900, which point up, and a small double hollow at 2349.")
def draw(c):
    page(c, FULL, H)
    for y0, empty, words in ((4.9, NEW, "empty beam: new"), (1.15, OLD, "empty beam: an hour old")):
        nu, a = absorbance(N, zeros=2, with_gas=SAMPLE, empty=empty)
        g = Graph(c, (0.9, y0, W - 0.35, y0 + 3.1), (900, 4100), (-0.05, 0.5))
        g.line(cut(nu, a, 900, 4100), SHAKE, 0.9)
        low = y0 < 3
        g.frame((0, 0.2, 0.4), (1000, 1500, 2000, 2500, 3000, 3500, 4000) if low else (), grid=False)
        say(c, g.x(1900), y0 + 2.75, words, pos="right")
    for a, b, words in ((1440, 1900, "water"), (3500, 3950, "water"), (2290, 2400, "CO$_2$")):
        x = (g.x(a) + g.x(b)) / 2
        c.segment((g.x(a), g.y(0.09)), (g.x(b), g.y(0.09)), color=INK, width=1.0)
        say(c, x, g.y(0.09) + 0.3, words)
    g.names("wavenumber, cm⁻¹")
    say(c, 0.1, H * 2.54 - 0.25, "absorbance", pos="right", color=GREY)
    says(c, 6.4, 0.37, "calculated, the liquid is invented")
