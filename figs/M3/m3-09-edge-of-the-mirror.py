"""M3, Chapter 9, fig:lum-edge. The still picture of the moving figure: what passes a film of 150 nm on glass, for two numbers of free electrons."""

from _m3_09 import CRACK, PULL, curve, mirror, page, plot, rainbow, says, through, words

from chb.figlib import FULL, figure

H = 2.95
COLOURS = "real"


@figure("m3-09-edge-of-the-mirror", size=(FULL, H), aspect="auto", kind="graph",
        alt="The share of light that passes a film, in percent, against the wavelength from 0.3 to 5 micrometres. With 10 to the 26 electrons in a cubic metre the curve stays near 80 percent up to about 3 micrometres and then "
            "falls slowly. Two short marks show the edge by the formula, 3.95 and 1.25 micrometres. With 10 to the 27 it falls to a few percent soon after one micrometre. A band of colours marks visible light, where both curves are high.")
def edge(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.25, 12.4, 6.3), (0.3, 5), (0, 100), (0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5), (0, 20, 40, 60, 80, 100), "wavelength in µm", "light that passes, in percent", grid=True)
    rainbow(c, lambda nm: at(nm / 1000, 0)[0], 1.25, 6.3, pale=0.72)
    for n, ink in ((1e26, PULL), (1e27, CRACK)):
        curve(c, at, lambda w, n=n: 100 * through(n, w), 0.3, 5, colour=ink, width=2.0, n=240)
        x, y = at(mirror(n), 0)
        c.segment((x, y), (x, y + 0.5), color=ink, width=2.2)
        words(c, x + (0.12 if n == 1e27 else 0), y + (0.4 if n == 1e27 else 0.75), f"edge, {mirror(n):.2f} µm", pos="right" if n == 1e27 else "center", gap=0, colour=ink)
    words(c, *at(1.75, 36), r"$10^{27}\ \text{electrons in 1 m}^3$", pos="right", gap=0, colour=CRACK)
    words(c, *at(2.35, 97), r"$10^{26}\ \text{electrons in 1 m}^3$", pos="right", gap=0, colour=PULL)
    says(c, 13.3, 0.25, "model", pos="left")
