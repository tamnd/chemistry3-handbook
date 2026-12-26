"""P5, Chapter 12, fig:ftr-check-wrong. Three spectra with one fault each."""

from _p5_10 import FULL, GREY, SHAKE, Graph, W, bold, figure, page, say, says
from _p5_12 import GRID, cut, light, np, signal, spectrum

H, N = 3.5, 4096
LOW, HIGH = 1000, 3300


def bands(strength):
    return sum(strength * h / (1 + (2 * (GRID - p) / w) ** 2) for p, h, w in ((1710, 0.8, 30), (2950, 0.27, 60), (1220, 0.15, 40)))


def ratio(sample, empty, top=2.0):
    nu, a = spectrum(np.minimum(sample, top), N, zeros=2)
    _, b = spectrum(np.minimum(empty, top), N, zeros=2)
    return cut(nu, -np.log10(np.abs(a) / np.abs(b)), LOW, HIGH)


def all_three():
    rng = np.random.default_rng(3)
    dry = light(False)
    noise = rng.normal(0, 3.0e-4, 65537)
    old = ratio(signal(light(False, water=2.6, co2=1.0) * 10 ** -bands(1)), signal(light(False, water=0.8, co2=1.6)))
    flat = ratio(signal(dry * 10 ** -bands(3.75)), signal(dry), 0.86)
    few = ratio(signal(dry * 10 ** -bands(1)) + noise, signal(dry))
    return (("K", old), ("L", flat), ("M", few))


@figure("p5-12-check-what-went-wrong", size=(FULL, H), kind="spectrum",
        alt="Three spectra, each with bands at 1220, 1710 and 2950. K also has a comb of thin lines around 1600 and a small hollow at 2349. L has a band at 1710 with a flat top. M has noise everywhere.")
def draw(c):
    page(c, FULL, H)
    for k, (name, p) in enumerate(all_three()):
        y0 = 6.25 - 2.55 * k
        g = Graph(c, (1.0, y0, W - 0.35, y0 + 2.2), (LOW, HIGH), (-0.08, 1.0))
        most = max(y for _, y in p) / 0.92
        g.line([(a, b / most) for a, b in p], SHAKE, 0.9)
        g.frame((), (1000, 1500, 2000, 2500, 3000) if k == 2 else (), grid=False)
        say(c, 0.5, y0 + 1.1, bold(name))
    g.names("wavenumber, cm⁻¹")
    say(c, 1.0, 0.37, "absorbance, each scaled to its top", pos="right", color=GREY)
    says(c, W - 0.35, 8.65, "calculated, invented liquid")
