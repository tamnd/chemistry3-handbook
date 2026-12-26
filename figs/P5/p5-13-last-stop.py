"""P5, Chapter 13, fig:sky-last-stop. What each layer of the air adds to the light that leaves, at 727 cm⁻¹."""

from _p5_13 import BACK, BITE, COOL, FULL, Frame, base, day, depth, figure, math, page, say, says, tint

H = 2.9


@figure("p5-13-last-stop", size=(FULL, H), kind="graph",
        alt="A curve that lies on its side: the height goes up from 0 to 20 kilometres, and to the right goes what each layer adds. The curve starts small at the ground, has its largest value at 7.3 kilometres and gets small again at 20. A pale strip from 3.5 to 12.2 kilometres is the part that counts.")
def draw(c):
    page(c, FULL, H)
    top = depth(420, 60)

    def adds(z):
        t = lambda h: top * (day(h)[1] / 1013.25) ** 2                # noqa: E731
        return (t(z - 0.01) - t(z + 0.01)) / 0.02 * math.exp(-t(z))

    zs = [0.02 + 0.05 * k for k in range(400)]
    best = max(zs, key=adds)
    most = adds(best)
    half = [z for z in zs if adds(z) > most / 2]
    assert abs(best - 7.3) < 0.1 and abs(half[0] - 3.5) < 0.1 and abs(half[-1] - 12.2) < 0.1, (best, half[0], half[-1])
    f = Frame(c, (0, 1.15), (0, 20), (1.3, 0.95, 8.2, 6.2))
    c.polygon([f(0, half[0]), f(1.15, half[0]), f(1.15, half[-1]), f(0, half[-1])], color=None, fill=tint(COOL, 0.88), layer=BACK)
    c.path([f(adds(z) / most, z) for z in zs], color=COOL, width=1.6)
    c.segment(f(0, best), f(1.15, best), color=BITE, width=0.8, dash="dashed")
    c.circle(f(1, best), 0.08, color=BITE, width=0.8, fill=BITE)
    c.arrow(f(0, 0), f(1.15, 0) + (0.3, 0), width=0.8)
    c.arrow(f(0, 0), f(0, 20) + (0, 0.3), width=0.8)
    for z in (0, 5, 10, 15, 20):
        c.tick(f(0, z), (1, 0))
        say(c, *(f(0, z) - (0.12, 0)), f"{z}", pos="left", size="footnotesize")
    say(c, 0.2, 6.95, "height, km")
    say(c, 8.5, 0.55, "what each layer adds", pos="left", size="footnotesize", color="mutedtext")
    say(c, 8.7, f(0, 15.5)[1], "few molecules, little light")
    say(c, 8.7, f(0, best)[1], "the last stop: 7.3 km", color=BITE)
    say(c, 8.7, f(0, 10.4)[1], "about 9 km thick", color=COOL)
    say(c, 8.7, f(0, 1.2)[1], "little gets out from here")
    says(c, 13.2, 6.95, "calculated with the small model")
