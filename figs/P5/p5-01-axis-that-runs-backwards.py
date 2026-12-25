"""P5, Chapter 1, fig:wlt-axis-that-runs-backwards. The comb of carbon monoxide on three axes."""

from _p5_01 import FULL, RIGHT, SHAKE, Frame, base, co_comb, figure, more, page, say, says

H = 3.6
AXES = (("over the wavelength, µm", (4.45, 4.98), (4.5, 4.6, 4.7, 4.8, 4.9), True), ("over the wavenumber, as in practice, $\\text{cm}^{-1}$", (2250, 2010), (2240, 2200, 2160, 2120, 2080, 2040), True),
        ("over the wavenumber, as in this volume for a law, $\\text{cm}^{-1}$", (2010, 2250), (2040, 2080, 2120, 2160, 2200, 2240), False))


@figure("p5-01-axis-that-runs-backwards", size=(FULL, H), kind="graph",
        alt="The same comb of 48 lines three times. Above, over the wavelength from 4.45 to 4.98 micrometres, more energy is on the left. In the middle, over the wavenumber from 2250 on the left to 2010 on the right, more energy is on the left. Below, from 2010 on the left to 2250 on the right, more energy is on the right.")
def draw(c):
    page(c, FULL, H)
    comb = co_comb()
    for k, (name, (left, right), ticks, back) in enumerate(AXES):
        y = 6.75 - 2.87 * k
        f = Frame(c, (min(left, right), max(left, right)), (0, 1), (0.5, y, 13.1, y + 1.4))

        def x(v, a=left, b=right):
            return 0.5 + 12.6 * (v - a) / (b - a)
        assert f.xr[0] < f.xr[1]
        c.segment((0.5, y + 1.4), (13.1, y + 1.4), color="muted", width=0.6)
        for _, place, size in comb:
            v = x(1e4 / place if k == 0 else place)
            c.segment((v, y + 1.4), (v, y + 1.4 - 1.28 * size), color=SHAKE, width=1.2)
        c.arrow((0.4, y), (13.4, y), width=0.8)
        for t in ticks:
            c.tick((x(t), y), (0, 1))
            say(c, x(t), y - 0.26, f"{t:g}", pos="center", size="footnotesize")
        say(c, 0.4, y + 1.78, name, color="mutedtext")
        more(c, 12.4 if not back else 10.6, y + 1.78, 1.0, left=back) if back else None
        if not back:
            c.arrow((12.4, y + 1.78), (13.4, y + 1.78), color=RIGHT, width=1.4)
            say(c, 12.3, y + 1.78, "more energy", pos="left", color=RIGHT)
    says(c, 13.4, 0.2, "measured places, calculated depths")
