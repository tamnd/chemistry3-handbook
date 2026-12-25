"""O3, Chapter 12: buffer test by step."""

from _o3_12 import BUFFER, fits
from _o3_12_draw import FULL, page, axes, CENTRE, measured, model, np, tint, words, figure


@figure("o3-12-buffer-test-by-step", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="Three graphs of the rate constant against the acid HA after two, three and four flasks. Each point has an error "
            "bar of 5 percent, and a band shows all straight lines that still fit. The band is wide after two flasks and "
            "narrow after four.")
def buffer_test_by_step(c):
    page(c, FULL, 2.85)
    for j, n in enumerate((2, 3, 4)):
        x0 = 1.2 + 4.3 * j
        at = axes(c, (x0, x0 + 3.5, 1.5, 5.75), (0, 0.1), (0, 3.5), [0, 0.04, 0.08], [0, 1, 2, 3], "[HA], mol/L", "", ywords=None if j == 0 else [""] * 4)
        x = np.linspace(0, 0.1, 51)
        band, (low, high) = fits(BUFFER[:n], 0.05, x)
        c.polygon([at(u, v[0]) for u, v in zip(x, band)] + [at(u, v[1]) for u, v in reversed(list(zip(x, band)))], fill=tint(CENTRE, 0.75), color=None, layer=1)
        for u, v in BUFFER[:n]:
            measured(c, *at(u, v), error=0.05 * v, scale=4.25 / 3.5)
        words(c, x0 + 1.75, 6.75, f"after {n} flasks")
        words(c, x0 + 1.75, 6.25, f"slope {1000 * low / 1000:.0f} to {high:.0f}", CENTRE)
    words(c, 0.2, 6.15, "$k_\\mathrm{obs}$", pos="right")
    words(c, 0.25, 0.25, "$k$ in $10^{-3}$ 1/s, slope in $10^{-3}$ L/(mol s)", "mutedtext", pos="right")
    model(c, 13.4, 0.25)
