"""P5, Chapter 8, fig:fcp-melt. One row with a mean of three steps and four widths of its bands."""

from _p5_08 import FULL, JUMP, Frame, W, axes, figure, hill, math, np, page, say, says, weight

H = 3.45


@figure("p5-08-bands-melt", size=(FULL, H), kind="spectrum",
        alt="The same row four times with wider and wider bands. With a width of 0.2 steps there are eight separate peaks. With half a step they touch. With one step only small waves are left on a hill. With one and a half steps there is one smooth hill.")
def draw(c):
    page(c, FULL, H)
    x = np.linspace(-2, 11, 900)
    for k, w in enumerate((0.2, 0.5, 1.0, 1.5)):
        y = 6.55 - 1.8 * k
        f = Frame(c, (-2, 11), (0, 1.1), (3.6, y, 13.0, y + 1.6))
        s = w / 2.35482
        g = sum(weight(v, 3) * np.exp(-((x - v) ** 2) / 2 / s**2) for v in range(16))
        hill(c, f, x, g / g.max(), JUMP, 0.78)
        c.segment(f(-2, 0), f(11, 0), width=0.9)
        say(c, 0.4, y + 0.85, "bands with")
        say(c, 0.4, y + 0.43, "one step width" if w == 1 else f"{w:g} steps width")
    f = Frame(c, (-2, 11), (0, 1), (3.6, 1.15, 13.0, 2))
    axes(c, f, (0, 2, 4, 6, 8, 10), left=False)
    say(c, 0.4, 0.35, "energy, in steps above the first band", color="mutedtext")
    says(c, W - 0.46, 0.35, "computed for a model")
