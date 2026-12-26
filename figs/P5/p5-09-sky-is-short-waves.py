"""P5, Chapter 9, fig:cfl-sky. The scattering of oxygen against the wavelength, and the fourth power."""

from _p5_09 import FULL, JUMP, MARK, OXYGEN, Frame, W, axes, curve, figure, np, page, say, says, strip

H = 2.85


@figure("p5-09-sky-is-short-waves", size=(FULL, H), kind="graph",
        alt="The scattering of one oxygen molecule against the wavelength from 300 to 720 nm. Five measured dots fall from 35.1 at 330 nm over 14.8 at 404, 4.55 at 532 and 1.95 at 660 to 1.41 at 710 nm. A line with the fourth power of the wavelength goes through the dots and lies a little below them in the ultraviolet.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (300, 730), (0, 45), (1.2, 1.45, W - 0.4, 6.4))
    strip(c, f(400, 0)[0], f(700, 0)[0], 1.2, 1.45)
    axes(c, f, ys=(0, 10, 20, 30, 40), y="scattering of one molecule, 10⁻²⁷ cm²")
    for nm in (300, 400, 500, 600, 700):
        say(c, f(nm, 0)[0], 0.95, str(nm), pos="center", size="footnotesize")
    x = np.linspace(302, 730, 200)
    curve(c, f, x, OXYGEN[532] * (532 / x) ** 4, JUMP, 1.4)
    for nm, v in OXYGEN.items():
        c.circle(f(nm, v), 0.1, color="ink", fill="ink", width=0.5, layer=MARK)
        say(c, f(nm, v)[0] + 0.18, f(nm, v)[1] + 0.27, f"{v:.3g}", size="footnotesize")
    say(c, *f(372, 27), "the fourth power, through the dot at 532 nm", color=JUMP)
    c.segment((f(371, 27)[0], f(371, 27)[1]), f(349, 24.8), color=JUMP, width=0.5)
    say(c, 1.2, 0.4, "wavelength in nm", color="mutedtext")
    says(c, W - 0.3, 0.4, "measured dots, computed line")
