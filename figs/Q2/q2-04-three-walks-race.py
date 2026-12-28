"""Q2, Chapter 4, fig:min-race. Height above the left valley against the number of the step, for three walks from (-1.00, 0.80)."""
from _q2_04 import FORCE, FULL, HYBRID, MB, SLOPE, STRUT, figure, frame, height, lines, math, page


@figure("q2-04-three-walks-race", size=(FULL, 3.0), kind="graph",
        alt="A graph of the height above the end against the number of the step, with a factor of 100 between the lines of the grid. The walk that learns falls like a stone and ends after 9 steps. The search along the line ends after 53 steps, and the fixed factor goes down on a straight line to 160 steps.")
def chart(c):
    page(c, FULL, 3.0)
    f = frame(c, (0, 168), (-9.2, 2.4), (1.55, 1.2, 12.9, 6.85))
    f.axes("", "", xticks=range(0, 161, 20), yticks=(-8, -6, -4, -2, 0, 2), yticklabels=("$10^{-8}$", "$10^{-6}$", "$10^{-4}$", "$10^{-2}$", "$1$", "$100$"), grid=True, over=0)
    lines(c, 7.2, 0.42, "number of the step")
    c.text((1.55, 7.2), STRUT + "height above the left valley", pos="right", gap=0)
    low = min(height(*MB.newton(-0.56, 1.44)), -146.6995172)
    walks = (("fixed factor 0.0002: 160 steps", MB.fixed(-1.0, 0.8, 0.0002)[0], SLOPE, (72, -2.5), "right"),
             ("search along the line: 53", MB.search(-1.0, 0.8)[0], FORCE, (49, -7.2), "right"), ("walk that learns: 9", MB.learned(-1.0, 0.8)[0], HYBRID, (11.5, -5), "right"))
    for (words, path, color, at, pos), n in zip(walks, (160, 53, 9), strict=True):
        assert len(path) - 1 == n
        pts = [f(k, max(-9.1, math.log10(max(height(*p) - low, 1e-12)))) for k, p in enumerate(path)]
        c.path(pts, color=color, width=1.8)
        c.point(pts[-1], color=color, r=2.4)
        c.text(f(*at), STRUT + words, pos=pos, gap=0, color=color, halo=True)
    c.point(f(0, math.log10(height(-1.0, 0.8) - low)), color="ink", r=2.6)
