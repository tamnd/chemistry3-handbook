"""P5, Chapter 9, fig:cfl-green-gap. The part of the photons that 1, 2 and 5 layers of the model leaf take."""

from _p5_09 import FULL, GREEN_A, Frame, W, WAVES, axes, curve, figure, leaf, page, say, says, strip

H = 2.95


@figure("p5-09-green-gap", size=(FULL, H), kind="spectrum",
        alt="The part of the photons that a model leaf takes, from 400 to 700 nm, for 1, 2 and 5 layers. All three curves are high in the blue and at 660 nm and low between 500 and 620 nm. With five layers the lowest part, near 540 nm, stands near one half, and with one layer near one tenth.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (400, 700), (0, 1.05), (1.3, 1.75, W - 1.9, 6.7))
    strip(c, f(400, 0)[0], f(700, 0)[0], 1.45, 1.75)
    axes(c, f, ys=(0, 0.5, 1), y="part of the photons that the leaf takes")
    for nm in range(400, 701, 50):
        say(c, f(nm, 0)[0], 1.15, str(nm), pos="center", size="footnotesize")
    keep = WAVES >= 400
    for n, dash, w in ((1, "solid", 1.0), (2, "dashed", 1.4), (5, "solid", 2.2)):
        t = 1 - 10 ** -leaf(n)
        curve(c, f, WAVES[keep], t[keep], GREEN_A, w, dash)
    for n, nm, up in ((1, 534, -0.06), (2, 534, 0.07), (5, 534, 0.09)):
        v = float((1 - 10 ** -leaf(n))[(nm - 380) // 2])
        say(c, *f(nm, v + up), f"{n} layer" + ("s" if n > 1 else ""), pos="center", color=GREEN_A)
    say(c, 1.3, 0.45, "wavelength in nm", color="mutedtext")
    says(c, W - 0.3, 0.45, "computed, the mixture is invented")
