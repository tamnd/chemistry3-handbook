"""P5, Chapter 9, fig:cfl-data-carotene. The measured curve of beta-carotene against the wavelength."""

from _p5_09 import CAROTENE, FULL, Frame, W, WAVES, axes, dye, figure, hill, page, say, says, strip

H = 2.7


@figure("p5-09-data-carotene", size=(FULL, H), kind="spectrum",
        alt="The measured coefficient of beta-carotene from 380 to 560 nm. It rises from 30,000 at 380 nm over a shoulder at 428 nm to 139,000 at 451 nm, has a second top of 112,000 near 477 nm, and is near zero from 530 nm on.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (380, 560), (0, 150), (1.4, 1.65, W - 0.5, 6.0))
    strip(c, f(400, 0)[0], f(560, 0)[0], 1.4, 1.65, low=400, high=560)
    keep = WAVES <= 560
    y = dye("beta_carotene") / 1000
    hill(c, f, WAVES[keep], y[keep], CAROTENE, 0.8, 1.5)
    axes(c, f, ys=(0, 50, 100, 150), y="ε divided by 1000, L/(mol cm)")
    for nm in range(400, 561, 40):
        say(c, f(nm, 0)[0], 1.1, str(nm), pos="center", size="footnotesize")
    top = float(y.max())
    say(c, *f(453, top + 6), "451 nm", size="small")
    say(c, 1.4, 0.45, "wavelength in nm", color="mutedtext")
    says(c, W - 0.3, 0.45, "measured in a solution")
