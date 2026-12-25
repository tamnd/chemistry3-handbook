"""P5, Chapter 8, fig:fcp-two-clocks. One swing of the iodine bond and the waves of green light on one scale of time."""

from _p5_08 import FULL, GREY, SHAKE, Frame, W, axes, figure, np, page, say, says, visible

H = 3.35
SWING = 156.4                          # fs, one swing of the bond of I2 from the step 213.3 cm-1
LIGHT = 1e15 * 540e-9 / 299792458      # fs, one wave of 540 nm
assert (round(LIGHT, 2), round(SWING / LIGHT)) == (1.80, 87)


@figure("p5-08-two-clocks", size=(FULL, H), kind="graph",
        alt="Above, a time of 156 femtoseconds. The length of the bond goes up and down once, and the green light makes 87 waves, so many that they look like a filled band. Below, the first tenth of this time, ten times larger: the bond has begun to grow, and the light has made nearly nine waves.")
def draw(c):
    page(c, FULL, H)
    green = visible(540)
    x0, x1 = 3.0, 13.1
    for y, end, ticks in ((5.35, SWING, (0, 50, 100, 150)), (1.15, SWING / 10, (0, 5, 10, 15))):
        f = Frame(c, (0, end), (0, 3), (x0, y, x1, y + 2.75))
        axes(c, f, ticks, left=False)
        t = np.linspace(0, end, 400)
        c.segment(f(0, 2.25), f(end, 2.25), color="light", width=0.8)
        c.path([f(a, 2.25 + 0.55 * np.sin(2 * np.pi * a / SWING)) for a in t], color=SHAKE, width=1.6)
        t = np.linspace(0, end, int(14 * end / LIGHT) + 1)
        c.path([f(a, 0.85 + 0.45 * np.sin(2 * np.pi * a / LIGHT)) for a in t], color=green, width=0.8 if end > 100 else 1.4)
        say(c, x0 - 0.25, f(0, 2.25)[1] + 0.22, "length of", pos="left", color=SHAKE)
        say(c, x0 - 0.25, f(0, 2.25)[1] - 0.22, "the bond", pos="left", color=SHAKE)
        say(c, x0 - 0.25, f(0, 0.85)[1] + 0.22, "green light,", pos="left", color=green)
        say(c, x0 - 0.25, f(0, 0.85)[1] - 0.22, "540 nm", pos="left", color=green)
    x = x0 + (x1 - x0) / 10
    c.polygon([(x0, 5.35), (x, 5.35), (x, 8.1), (x0, 8.1)], color=GREY, width=1.0)
    c.segment((x0, 4.8), (x0, 3.95), color=GREY, width=0.8, dash="dashed")
    c.segment((x, 5.35), (x, 4.8), color=GREY, width=0.8, dash="dashed")
    c.segment((x, 4.8), (x1, 3.95), color=GREY, width=0.8, dash="dashed")
    say(c, x0 + 0.2, 4.3, "ten times larger", color=GREY)
    say(c, x1, 4.6, "time in fs", pos="left", color="mutedtext")
    say(c, x0, 0.3, "time in fs", color="mutedtext")
    says(c, W - 0.3, 0.3, "computed from 213.3 cm⁻¹ and 540 nm")
