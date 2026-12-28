"""P5, Chapter 13, fig:sky-wings. The tent of the optical depth, on a scale of factors of ten."""

from _p5_13 import BACK, BAND, BITE, COOL, FULL, Frame, base, depth, edge, figure, math, page, say, says, tint

H = 2.8


@figure("p5-13-wings-that-fall-evenly", size=(FULL, H), kind="graph",
        alt="A tent with two straight sides. The top stands at 667 per centimetre and at about one thousand. Each side falls by a factor of ten on 26 per centimetre. The sides cross the line of one at 586 and at 748. Between them the ground is hidden.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (540, 794), (-2, 3.4), (1.3, 0.95, 12.8, 5.9))
    e = edge(420)
    y = lambda nu: math.log10(depth(420, nu - BAND))                  # noqa: E731
    c.polygon([f(BAND - e, 0), f(BAND, y(BAND)), f(BAND + e, 0)], color=None, fill=tint(COOL, 0.85), layer=BACK)
    c.path([f(nu, y(nu)) for nu in (540, BAND, 794)], color=COOL, width=1.8)
    c.segment(f(540, 0), f(794, 0), color=BITE, width=1.0, dash="dashed")
    for s in (-1, 1):
        c.circle(f(BAND + s * e, 0), 0.08, color=BITE, width=0.8, fill=BITE)
        say(c, *(f(BAND + s * e, 0) + (0.12 * s, 0.25)), f"{BAND + s * e:.0f}", pos="right" if s > 0 else "left", color=BITE)
    say(c, *(f(BAND, 0.9)), "the ground is hidden", pos="center")
    say(c, *(f(BAND, 0.35)), f"{2 * round(e, 1):.0f} cm⁻¹ wide", pos="center", size="footnotesize")
    say(c, *(f(545, 0.27)), "one", color=BITE, size="footnotesize")
    say(c, *(f(565, -1.0)), "the ground is seen", size="footnotesize", color="mutedtext")
    say(c, *(f(769, -1.0)), "the ground is seen", pos="left", size="footnotesize", color="mutedtext")
    base(c, f, "wavenumber, cm⁻¹", range(550, 791, 50))
    c.arrow(f(540, -2), f(540, 3.4) + (0, 0.25), width=0.8)
    for k, w in ((-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100"), (3, "1000")):
        c.tick(f(540, k), (1, 0))
        say(c, *(f(540, k) - (0.12, 0)), w, pos="left", size="footnotesize")
    say(c, 0.2, 6.6, "optical depth of the whole air")
    says(c, 13.2, 6.6, "calculated, 420 ppm")
