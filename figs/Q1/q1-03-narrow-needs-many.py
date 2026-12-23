"""Q1, Chapter 3, fig:ope-narrow-needs-many. Two bells in the place, with spreads of 0.5 and 1, and the chances of the momenta in them."""

from _q1_03 import GREY, KINETIC, SQUARE, W95, frame, math, np, page, text, under

from chb.figlib import figure

H = 2.65
us = np.linspace(-12, 12, 4801)
STEP = us[1] - us[0]


def bell(s):
    return lambda x: math.exp(-x * x / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


def momenta(s):
    """The chance of each momentum (in units of hbar over the unit of length), summed from the waves: the square of the Fourier integral."""
    root = np.array([math.sqrt(bell(s)(u)) for u in us])
    return lambda k: (float(np.sum(root * np.cos(k * us))) * STEP) ** 2 / (2 * math.pi)


for s in (0.5, 1.0):
    ks = np.linspace(-6, 6, 241)
    m = np.array([momenta(s)(k) for k in ks]) * 0.05
    assert abs(m.sum() - 1) < 1e-3 and abs(math.sqrt((m * ks * ks).sum()) - 1 / (2 * s)) < 2e-3


@figure("q1-03-narrow-needs-many", size=(W95, H), kind="graph",
        alt="Four graphs. Upper row, chance of each place: a narrow high hill on the left, a hill twice as wide and half as high on the right. Lower row, chance of each momentum: under the narrow hill a wide low one, under the "
            "wide hill a narrow high one.")
def narrow(c):
    page(c, W95, H)
    for i, s in enumerate((0.5, 1.0)):
        x0 = 0.45 + 6.25 * i
        text(c, x0 + 2.6, 6.45, ("half the width in the place", "a wide bump")[i], SQUARE)
        f = frame(c, (-3.5, 3.5), (0, 0.88), (x0, 4.0, x0 + 5.2, 6.0))
        f.axes("x", "", "", "", xticks=(0,), xticklabels=[""], yticks=(), over=0.1)
        under(c, f, bell(s), -3.5, 3.5)
        f.curve(bell(s), -3.5, 3.5, color=SQUARE, width=1.8)
        g = frame(c, (-3.5, 3.5), (0, 0.88), (x0, 1.0, x0 + 5.2, 3.0))
        g.axes("p", "", "", "", xticks=(0,), xticklabels=[""], yticks=(), over=0.1)
        w = momenta(s)
        under(c, g, w, -3.5, 3.5, KINETIC, 0.85)
        g.curve(w, -3.5, 3.5, color=KINETIC, width=1.8)
        text(c, x0 + 2.6, 0.4, ("twice the width in the momentum", "a narrow bump")[i], KINETIC)
    c.segment((0.7, 3.5), (12.4, 3.5), color=GREY, width=0.4)
