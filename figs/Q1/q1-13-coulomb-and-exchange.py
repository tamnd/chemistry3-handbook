"""Q1, Chapter 13, fig:scf-coulomb-and-exchange. The two clouds of beryllium, the product of the two orbitals, and what they push."""
from _q1_13 import FILL, FULL, GAIN, KINETIC, ONE, TWO, frame, math, np, page, tint

from chb.figlib import figure

r = np.linspace(1e-4, 14, 14001)
STEP = r[1] - r[0]


def area(y):
    return float(((y[1:] + y[:-1]) / 2).sum() * STEP)


def push(a, b):
    """The push of the radial charge a on the radial charge b."""
    inside = np.concatenate([[0], np.cumsum((a[1:] + a[:-1]) / 2) * STEP])
    outer = a / r
    outside = np.concatenate([[0], np.cumsum((outer[1:] + outer[:-1]) / 2) * STEP])
    return area(b * (inside / r + outside[-1] - outside))


S1 = 2 * 3.685**1.5 * np.exp(-3.685 * r)
S2 = r * np.exp(-0.956 * r)
S2 = S2 - area(S1 * S2 * r * r) * S1
S2 = S2 / math.sqrt(area(S2 * S2 * r * r))
ONES, TWOS, PRODUCT = (r * S1) ** 2, (r * S2) ** 2, S1 * S2 * r * r


@figure("q1-13-coulomb-and-exchange", size=(FULL, 3.1), kind="graph",
        alt="Two graphs under each other against the distance from the nucleus, 0 to 6 bohr. Top: the cloud of 1s is a high narrow hill near 0.27 bohr, and the cloud of 2s a low wide hill near 2 bohr. "
            "Their push J twelve is 0.48 hartree. Bottom, on the same scale: the product of the two orbitals is a small hill of plus and minus parts near the nucleus. Its push on itself, K twelve, is 0.02 hartree.")
def clouds(c):
    page(c, FULL, 3.1)
    j, k = push(ONES, TWOS), push(PRODUCT, PRODUCT)
    assert abs(area(ONES) - 1) < 1e-4 and abs(area(PRODUCT)) < 1e-6 and 17 < j / k < 25, (j, k)
    keep = r <= 6
    x = r[keep][::20]
    for y0, y1, lo in ((4.35, 6.95, 0.0), (1.15, 3.5, -0.8)):
        f = frame(c, (0, 6), (lo, 2.2 if lo == 0 else 1.2), (0.9, y0, 9.0, y1))
        f.axes("r" if lo else "", "", "a_0" if lo else "", xticks=range(7), yticks=(0, 1, 2) if lo == 0 else (0, 1), xticklabels=[str(i) for i in range(7)] if lo else [""] * 7, xat=lo, over=0.2)
        if lo == 0:
            for y, colour in ((ONES, ONE), (TWOS, TWO)):
                pts = f.pts(x, y[keep][::20])
                c.path([f(0, 0), *pts, f(6, 0)], closed=True, color=None, fill=tint(colour, 0.75), opacity=0.8, layer=FILL)
                c.path(pts, color=colour, width=1.5)
            c.text(f(0.75, 1.55), "cloud of 1s", pos="right", color=ONE)
            c.text(f(2.6, 0.72), "cloud of 2s", pos="right", color=TWO)
        else:
            y = PRODUCT[keep][::20]
            for part, colour in ((np.maximum(y, 0), ONE), (np.minimum(y, 0), TWO)):
                c.path([f(0, 0), *f.pts(x, part), f(6, 0)], closed=True, color=None, fill=tint(colour, 0.6), layer=FILL)
            c.segment(f(0, 0), f(6, 0), color="muted", width=0.7)
            c.path(f.pts(x, y), color=GAIN, width=1.5)
            c.text(f(1.9, 0.45), "product of 1s and 2s", pos="right", color=GAIN)
    c.label((11.5, 5.95), r"J_{12}", pos="center", color=KINETIC, size="large")
    c.text((11.5, 5.35), rf"{j:.2f} $E_\mathrm{{h}}$", color=KINETIC)
    c.label((11.5, 2.75), r"K_{12}", pos="center", color=GAIN, size="large")
    c.text((11.5, 2.15), rf"{k:.3f} $E_\mathrm{{h}}$", color=GAIN)
