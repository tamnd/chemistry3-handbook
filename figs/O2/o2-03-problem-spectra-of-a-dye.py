"""O2, Chapter 3, fig:imi-problem-bands. An invented dye with the number 7.0, at five pH values, for the problem."""
# invented: the tops at 390 and 460 nm, the heights and the widths. The heights are chosen so that the curves cross near 425 nm and the band
# without a proton is less than 0.003 at 460 nm

from _o2_03 import axes, figure, np, page, words

HALF = 1450.0


def curve(x, middle, height):
    return height * np.exp(-np.log(2) * ((1e7 / x - 1e7 / middle) / HALF) ** 2)


@figure("o2-03-problem-spectra-of-a-dye", size=(4.77, 2.7), aspect="auto", kind="spectrum",
        alt="A graph with the wavelength from 340 to 540 nanometres across and the height up to 1.5. Five curves. At pH 5.5 almost all of the light is taken "
            "up in a band at 460 nanometres. As the pH goes up to 8.5, this band becomes lower and a band at 390 nanometres becomes higher. All "
            "curves go through one point near 425 nanometres.")
def bands(c):
    page(c, 4.77, 2.7)
    at = axes(c, (1.2, 1.25, 11.7, 6.0), (340, 540), (0, 1.75), range(350, 541, 50),
              [(0, "$0$"), (0.5, "$0.5$"), (1, "$1$"), (1.5, "$1.5$")], "wavelength in nm", "height")
    x = np.linspace(340, 540, 301)
    # the height of the band without a proton that lets the two cross at 425 nm
    low = float(curve(425.0, 460, 1.0) / curve(425.0, 390, 1.0))
    assert curve(460.0, 390, low) < 0.01
    # each curve has its pH at its higher top
    for ph, dash, place in ((5.5, "solid", (460, 1.06)), (6.2, "dashed", (460, 0.74)), (7.0, "solid", (390, 0.62)), (7.8, "dash dot", (390, 1.04)),
                            (8.5, "dotted", (390, 1.57))):
        f = 1 / (1 + 10 ** (ph - 7.0))
        colour = "accent" if ph == 7.0 else "ink"
        c.path([at(a, b) for a, b in zip(x, curve(x, 460, f) + curve(x, 390, low * (1 - f)), strict=True)], color=colour, width=1.3, dash=dash)
        words(c, *at(*place), f"pH {ph}", colour)
