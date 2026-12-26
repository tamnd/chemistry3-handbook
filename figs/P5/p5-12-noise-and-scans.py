"""P5, Chapter 12, fig:ftr-noise. A trace of hydrogen chloride after 1, 4 and 16 scans."""

from _p5_10 import FULL, GREY, INK, SHAKE, Graph, W, figure, page, say, says
from _p5_12 import absorbance, cut, light, np, signal

H, N = 3.3, 16384
TRACE, EMPTY = signal(light(strength=0.05))[:N], signal(light(False))[:N]
LOW, HIGH = 2770, 3000


def curves():
    rng = np.random.default_rng(12)
    gas = [TRACE + rng.normal(0, 200e-6, N) for _ in range(16)]
    calm = EMPTY + rng.normal(0, 20e-6, N)
    out = []
    for n in (1, 4, 16):
        nu, a = absorbance(N, zeros=2, with_gas=np.mean(gas[:n], axis=0), empty=calm)
        quiet = a[(nu > 2480) & (nu < 2580)]
        out.append((n, cut(nu, a, LOW, HIGH), float(quiet.std())))
    nu, a = absorbance(N, zeros=2, with_gas=TRACE, empty=EMPTY)
    return [*out, (0, cut(nu, a, LOW, HIGH), 0.0)]


@figure("p5-12-noise-and-scans", size=(FULL, H), kind="spectrum",
        alt="Four spectra one above the other from 2770 to 3000 wavenumbers. In the lowest one, after one scan, the noise hides nearly all the lines. After four scans the high lines stand out. After sixteen scans the row of lines is easy to see. The top one has no noise and shows seven or more thin lines of the same width.")
def draw(c):
    page(c, FULL, H)
    g = Graph(c, (2.1, 1.1, W - 0.35, 8.0), (LOW, HIGH), (-0.012, 0.118))
    most = max(y for _, y in curves()[-1][1])
    assert abs(most - 0.0105) < 0.0015, most
    for k, (n, p, sd) in enumerate(curves()):
        up = 0.033 * k - (0.006 if k == 3 else 0)
        assert n == 0 or abs(sd / (0.004 / n ** 0.5) - 1) < 0.3, (n, sd)
        g.line([(a, b + up) for a, b in p], GREY if k == 3 else SHAKE, 0.8)
        say(c, 1.95, g.y(up) + 0.1, ("1 scan", "4 scans", "16 scans", "no noise")[k], pos="left", color=INK)
    x = LOW + 5
    c.segment((g.x(x), g.y(0.104)), (g.x(x), g.y(0.114)), color=INK, width=1.6)
    say(c, g.x(x) + 0.15, g.y(0.109), "absorbance 0.010", pos="right")
    g.frame((), (2800, 2850, 2900, 2950, 3000), grid=False)
    g.names("wavenumber, cm⁻¹")
    says(c, 6.4, 0.32, "calculated")
