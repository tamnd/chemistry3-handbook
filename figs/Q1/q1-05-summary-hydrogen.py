"""Q1, Chapter 5, fig:hat-summary-hydrogen. Two problems and their numbers, two curves for one cloud, the levels and the red line."""

from _q1_05 import A0, FULL, INK, KINETIC, LIGHT, RADIAL, SQUARE, TOTAL, WALL, density, frame, np, page, shape, shell, text, under, wave

from chb.figlib import figure

COLOURS = "real"
H = 3.0


@figure("q1-05-summary-hydrogen", size=(FULL, H), kind="drawing",
        alt="Three parts. Left: the shape of a p function, marked direction, l and m, over a wave with one zero, marked distance, n and l. Middle: the density of 1s, highest at the nucleus, over the radial distribution with a hill at 53 picometres. "
            "Right: the levels 1 to 4 with an arrow from 3 to 2 and a dark strip with one red line at 656.47 nanometres.")
def whole(c):
    page(c, FULL, H)
    for x in (4.6, 9.05):
        c.segment((x, 0.4), (x, 7.2), color=WALL, width=0.4)
    shape(c, (1.3, 5.15), 1.25, "pz")
    text(c, 2.6, 5.45, "direction", INK, "right", gap=0, size="small")
    text(c, 2.6, 4.9, r"$\ell$ and $m_\ell$", INK, "right", gap=0, size="small")
    f = frame(c, (0, 1400), (-0.45, 0.45), (0.4, 0.9, 4.2, 3.0))
    wave(c, [f(r, float(r / A0 * RADIAL[3, 1](r / A0))) for r in np.linspace(0, 1400, 301)], f(0, 0)[1])
    c.segment(f(0, 0), f(1430, 0), color=INK, width=0.6)
    text(c, 2.6, 3.25, "distance", INK, "right", gap=0, size="small")
    text(c, 2.6, 2.7, r"$n$ and $\ell$", INK, "right", gap=0, size="small")
    for y, g, words in ((4.3, lambda r: float(density(r) / density(0)), "density"), (0.9, lambda r: float(shell(1, 0, r) / shell(1, 0, A0)), "radial distribution")):
        f = frame(c, (0, 250), (0, 1), (5.1, y, 8.7, y + 1.95))
        under(c, f, g, 0, 250)
        c.path([f(r, g(r)) for r in np.linspace(0, 250, 160)], color=SQUARE, width=1.7)
        c.segment(f(0, 0), f(255, 0), color=INK, width=0.6)
        c.segment(f(0, 0), f(0, 1.1), color=INK, width=0.6)
        text(c, 6.9, y + 2.5, words, INK, size="small")
        if y < 2:
            c.segment(f(A0, 0), f(A0, 1), color=INK, width=0.7, dash="dashed")
            text(c, *f(A0, 0), "53 pm", INK, "below", gap=3)
    at = lambda n: 2.6 + 4.2 * (1 - 1 / n ** 2)
    for n in (1, 2, 3, 4):
        c.segment((10.2, at(n)), (12.0, at(n)), color=TOTAL, width=1.6)
        text(c, 10.1, at(n) + (0.1 if n == 4 else 0), str(n), INK, "left", gap=0)
    c.arrow((11.1, at(3)), (11.1, at(2)), color=KINETIC, width=1.5)
    text(c, 11.9, 4.4, r"$E_n = -\dfrac{13.6\ \mathrm{eV}}{n^2}$", INK, size="footnotesize")
    c.path([(9.6, 1.1), (13.0, 1.1), (13.0, 1.9), (9.6, 1.9)], closed=True, color=None, fill="#111111")
    x = 9.6 + 3.4 * (656.47 - 400) / 300
    c.segment((x, 1.13), (x, 1.87), color="#FF4040", width=2.0)
    text(c, 11.4, 0.7, "656.47 nm", LIGHT[3], gap=0)
