"""P5, Chapter 9, fig:cfl-data-strips. The band against the wavenumber with nine strips."""

from _p5_09 import CAROTENE, FULL, Frame, W, WAVES, axes, curve, dye, figure, np, page, say, says, tint

H = 2.9


@figure("p5-09-data-area-in-strips", size=(FULL, H), kind="graph",
        alt="The same band against the wavenumber from 17,500 to 27,000 per centimetre, with nine bars, each 1000 wide. The bars grow from nearly zero at 18,500 to 132,000 at 22,500 and fall to 30,000 at 26,500. The curve goes over the bars and cuts off as much as it leaves out.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (17500, 27500), (0, 150), (1.4, 1.45, W - 0.5, 6.45))
    nu, y = 1e7 / WAVES[::-1], dye("beta_carotene")[::-1] / 1000
    for m in range(18500, 26501, 1000):
        h = float(np.interp(m, nu, y))
        c.polygon([f(m - 500, 0), f(m + 500, 0), f(m + 500, h), f(m - 500, h)], color=CAROTENE, width=0.8, fill=tint(CAROTENE, 0.8), layer=1)
        say(c, *f(m - (150 if 5 < h < 10 else 0), h + 6 if h < 5 else 17 if h < 10 else 9), f"{h:.0f}" if h >= 1 else f"{h:.1f}", pos="center", size="footnotesize")
    keep = (nu >= 17900) & (nu <= 26350)
    curve(c, f, nu[keep], y[keep], "ink", 1.4)
    axes(c, f, range(18000, 27001, 1000), (0, 50, 100, 150), y="ε divided by 1000, L/(mol cm)")
    say(c, 1.4, 0.45, "wavenumber in cm⁻¹, more energy to the right", color="mutedtext")
    says(c, W - 0.3, 0.45, "measured curve")
