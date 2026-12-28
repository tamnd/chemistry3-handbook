"""M2, Chapter 8, fig:mse-check-edge. Three curves: a step near 540 nm, a bite around 610 nm and a bite around 440 nm."""

from _m2_08 import FULL, WAVES, figure, np, page, passes, pl, rainbow, say


def bite(m, w, deep):
    return 1 - deep * np.exp(-0.5 * ((WAVES - m) / w) ** 2)


@figure("m2-08-check-edge-or-ion", size=(FULL, 2.2), kind="spectrum",
        alt="Three curves of the share of the light that passes against the wavelength from 400 to 700 nanometres. In A it is zero up to 520 and rises in a step to one at 540. In B it "
            "is near one in the violet and blue, falls almost to zero around 610 and rises again a little at 700. In C it is about four tenths at 400, almost zero at 440 and near one from 520 on.")
def three(c):
    page(c, FULL, 2.2)
    say(c, 0.3, 5.25, "share that passes", pos="right")
    for x0, name, v in ((0.7, "A", passes(540, 5)), (5.0, "B", bite(610, 42, 0.96)), (9.3, "C", bite(440, 30, 0.96))):
        f = pl.Frame(c, (400, 700), (0, 1.15), box=(x0, 1.7, x0 + 3.7, 4.3))
        f.axes(x="", y="", xticks=[], yticks=[0, 1])
        c.path([f(w, u) for w, u in zip(WAVES, v, strict=True) if 400 <= w <= 700], color="ink", width=1.8)
        rainbow(c, f, 1.1, 1.55)
        say(c, x0 + 1.85, 4.65, name)
        for w in (400, 500, 600, 700):
            say(c, f(w, 0)[0], 0.8, str(w))
    say(c, 6.85, 0.3, "wavelength in nm")
