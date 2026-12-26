"""P5, Chapter 12, fig:ftr-full. A spike that is cut off, and the spectrum that comes out."""

from _p5_10 import FULL, GREY, SHAKE, WRONG, Graph, W, figure, page, say, says
from _p5_12 import GRID, cut, light, np, pairs, signal, spectrum, way

H, N, FULL_AT = 3.0, 2048, 0.86           # the detector ends at 0.86 of the spike of the empty machine
TRUE = sum(h / (1 + (2 * (GRID - p) / w) ** 2) for p, h, w in ((1710, 3.0, 30), (2950, 1.0, 60), (1220, 0.45, 40)))
EMPTY, SAMPLE = signal(light(False)), signal(light(False) * 10 ** -TRUE)


def seen(top):
    """The absorbance when the signal cannot rise above top."""
    nu, a = spectrum(np.minimum(SAMPLE, top), N, zeros=4)
    _, b = spectrum(np.minimum(EMPTY, top), N, zeros=4)
    return nu, -np.log10(np.abs(a) / np.abs(b))


@figure("p5-12-full-detector", size=(FULL, H), kind="spectrum",
        alt="Left, a spike whose top is cut off. Right, two spectra. The true one has a band with the height 3 at 1710. The one from the cut signal is flat there at about 1.7, with a sharp horn on each side. At 2950 it is a little higher than the true one.")
def draw(c):
    page(c, FULL, H)
    a = Graph(c, (0.5, 1.1, 4.1, 6.1), (-16, 16), (-0.55, 1.1))
    k = np.arange(26)
    half = pairs(1e4 * way(k), SAMPLE[k])
    whole = [(-x, y) for x, y in half[:0:-1]] + half
    a.line(whole, GREY, 1.0, "dashed")
    a.line([(x, min(y, FULL_AT)) for x, y in whole], WRONG, 1.7)
    c.segment((a.r[0], a.y(FULL_AT)), (a.r[2], a.y(FULL_AT)), color=GREY, width=0.7, dash="dotted")
    a.frame((), [(-10, "−10"), (0, "0"), (10, "10")], grid=False)
    say(c, a.r[0], 6.75, "the raw signal, way in µm", pos="right")
    say(c, a.r[2] + 0.1, a.y(FULL_AT) - 0.75, ["the detector", "ends here"], pos="left", color=GREY)
    g = Graph(c, (5.4, 1.1, W - 0.35, 6.1), (1000, 3300), (0, 3.2))
    nu, low = seen(FULL_AT)
    middle = [y for x, y in cut(nu, low, 1705, 1715)]
    assert 1.65 < min(middle) < 1.75 and abs(max(y for _, y in cut(nu, low, 2900, 3000)) - 1.05) < 0.01
    assert abs(FULL_AT / SAMPLE[0] - 0.95) < 0.003
    g.line(cut(GRID, TRUE, 1000, 3300)[::60], GREY, 1.0, "dashed")
    g.line(cut(nu, low, 1000, 3300), SHAKE, 1.5)
    g.frame((0, 1, 2, 3), (1000, 1500, 2000, 2500, 3000))
    g.names("wavenumber, cm⁻¹")
    say(c, 5.3, 6.75, "absorbance", pos="right", color=GREY)
    say(c, g.x(1790), g.y(2.8), "true", pos="right", color=GREY)
    say(c, g.x(1790), g.y(1.75), "from the cut signal", pos="right", color=SHAKE)
    says(c, 0.5 + 1.8, 0.32, "calculated")
