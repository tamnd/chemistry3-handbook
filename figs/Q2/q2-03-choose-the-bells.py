"""Q2, Chapter 3, fig:bas-choose. Two bells with the exponents 0.10 and 0.60, their best weights and the share that is missed. The moving figure is interactive/choose-the-bells."""
from _q2_03 import FULL, HF, INK, PM, STRUT, WAVE, bell, figure, frame, lines, math, np, page


def with_atom(g):
    """The overlap of a normalized bell with the normalized function of hydrogen."""
    a = 1 / (2 * math.sqrt(g))
    i0 = math.exp(a * a) * math.erfc(a) * math.sqrt(math.pi) / (2 * math.sqrt(g))
    i1 = (1 - i0) / (2 * g)
    return 4 * math.sqrt(math.pi) * (2 * g / math.pi) ** 0.75 * (i0 - i1) / (2 * g)


def best(g, h):
    """The best weights of two bells and the share that they miss."""
    s, a, b = (2 * math.sqrt(g * h) / (g + h)) ** 1.5, with_atom(g), with_atom(h)
    x, y = (a - s * b) / (1 - s * s), (b - s * a) / (1 - s * s)
    q = x * a + y * b
    return x / math.sqrt(q), y / math.sqrt(q), 1 - q


@figure("q2-03-choose-the-bells", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The function of hydrogen dashed, two thin bells with the exponents 0.10 and 0.60, and their weighted sum as a thick red curve, against the distance from the nucleus from 0 to 200 pm. The words say: missed 0.7 percent.")
def choose(c):
    page(c, FULL, 2.6)
    f = frame(c, (0, 205), (0, 1.05), (1.35, 1.1, 13.0, 5.95))
    f.axes("", "", grid=True, xticks=[0, 50, 100, 150, 200], yticks=[0, 0.5, 1.0], yticklabels=["0", "0.5", "1"])
    r, k = np.linspace(0, 205, 300), math.sqrt(math.pi)
    x, y, miss = best(0.1, 0.6)
    one, two = k * x * bell(0.1, r / PM), k * y * bell(0.6, r / PM)
    c.curve([f(a, b) for a, b in zip(r, one, strict=True)], color=HF, width=1.0)
    c.curve([f(a, b) for a, b in zip(r, two, strict=True)], color=HF, width=1.0, dash="dotted")
    c.curve([f(a, b) for a, b in zip(r, one + two, strict=True)], color=WAVE, width=1.8)
    c.curve([f(a, b) for a, b in zip(r, np.exp(-r / PM), strict=True)], color=INK, width=1.3, dash="dashed")
    lines(c, *f(95, 0.88), "exponents 0.10 and 0.60", f"best weights {x:.3f} and {y:.3f}", f"missed: {100 * miss:.1f} percent", pos="right", step=0.5)
    c.text((0.1, 6.35), STRUT + "height, 1 = the function at the nucleus", pos="right", gap=0)
    c.text((7.2, 0.25), STRUT + "distance from the nucleus, pm")
    assert abs(best(0.15162322, 0.85181812)[2] - 0.0031581) < 1e-6
