"""T2, Chapter 4, fig:mfx-three-laws-side-by-side. Newton, Fourier and Fick on three cards of one size, each with the same slice."""

from _t2 import COLOUR, page, slice_, words

from chb.figlib import FULL, figure

CARDS = (("Newton", "momentum", "speed", "viscosity"),
         ("Fourier", "heat", "temperature", "conductivity"),
         ("Fick", "molecules", "concentration", "diffusion"))


@figure("t2-04-three-laws-side-by-side", size=(FULL, 3.1), kind="drawing",
        alt="Three cards of equal size. Newton: momentum crosses a slice down the slope of the speed, with the viscosity. Fourier: "
            "heat, down the slope of the temperature, with the thermal conductivity. Fick: molecules, down the slope of the "
            "concentration, with the diffusion coefficient.")
def views(c):
    page(c, FULL, 3.1)
    for k, (who, kind, slope, number) in enumerate(CARDS):
        x = 0.3 + 4.4 * k
        c.rounded_rect(x, 0.2, x + 4.1, 7.6, 0.15, color=COLOUR[kind], width=1.2)
        words(c, x + 2.05, 7.15, who, colour=COLOUR[kind])
        slice_(c, x + 0.45, 2.75, 3.2, 3.3, kind, profile=((0, 1), (1, 0.15)), axis=slope, dx=False)
        words(c, x + 0.3, 2.1, "crosses:", pos="right", colour="mutedtext")
        words(c, x + 1.75, 2.1, kind, pos="right")
        words(c, x + 0.3, 1.45, "slope:", pos="right", colour="mutedtext")
        words(c, x + 1.75, 1.45, slope, pos="right")
        words(c, x + 0.3, 0.8, "number:", pos="right", colour="mutedtext")
        words(c, x + 1.75, 0.8, number, pos="right")
