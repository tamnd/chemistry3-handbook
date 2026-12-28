"""M3, Chapter 9, fig:lum-check-clear. What passes three films."""

from _m3_09 import CRACK, LINE, PULL, curve, page, plot, rainbow, says, through, words

from chb.figlib import FULL, figure

H = 2.8
COLOURS = "real"


@figure("m3-09-check-clear-or-not", size=(FULL, H), aspect="auto", kind="graph",
        alt="The share of light that passes three films, in percent, against the wavelength from 0.3 to 5 micrometres. Film A stays high to about 3 micrometres. Film B is high in the visible and falls "
            "soon after one micrometre. Film C passes hardly any light, not even in the visible.")
def clear(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.25, 12.4, 6.0), (0.3, 5), (0, 100), (0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5), (0, 20, 40, 60, 80, 100), "wavelength in µm", "light that passes, in percent", grid=True)
    rainbow(c, lambda nm: at(nm / 1000, 0)[0], 1.25, 6.0, pale=0.72)
    for n, name, ink, w, dx, dy in ((1e26, "A", PULL, 2.6, 0, 0.35), (1e27, "B", CRACK, 1.4, 0.35, 0.1), (1e28, "C", LINE, 0.75, 0.3, 0.3)):
        curve(c, at, lambda u, n=n: 100 * through(n, u), 0.3, 5, colour=ink, width=2.0, n=240)
        x, y = at(w, 100 * through(n, w))
        words(c, x + dx, y + dy, name, colour=ink)
    says(c, 13.3, 0.25, "model", pos="left")
