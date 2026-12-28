"""M2, Chapter 8, fig:mse-check-colour. The step of a solid with a gap of 2.0 eV. No colour is given away."""

from _m2_08 import FULL, WAVES, edge, figure, page, passes, pl, rainbow, say

assert edge(2.0) == 620


@figure("m2-08-check-colour-of-a-gap", size=(FULL, 1.9), kind="spectrum",
        alt="The share of the light that passes against the wavelength from 400 to 700 nanometres. It is zero up to about 600 and rises in a steep step to one before 640. Under it a "
            "strip with all the colours of the visible light.")
def step(c):
    page(c, FULL, 1.9)
    f = pl.Frame(c, (400, 700), (0, 1.15), box=(1.5, 1.75, 12.6, 4.1))
    f.axes(x="", y="", xticks=[], yticks=[0, 1])
    c.path([f(w, v) for w, v in zip(WAVES, passes(620), strict=True) if 400 <= w <= 700], color="ink", width=2.0)
    say(c, 0.5, 4.5, "share that passes", pos="right")
    rainbow(c, f, 1.1, 1.6)
    for w in (400, 500, 600, 700):
        say(c, f(w, 0)[0], 0.8, str(w))
    say(c, 7.05, 0.3, "wavelength in nm")
