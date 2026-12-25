"""P5, Chapter 4, fig:shk-weakness. The areas of the bands of hydrogen chloride for one to four steps, in powers of ten."""

from itertools import pairwise

from _p5_04 import (
    FULL,
    GREY,
    MARK,
    SHAKE,
    Frame,
    across,
    areas,
    figure,
    math,
    page,
    places,
    say,
    says,
    upright,
)

H = 2.8


@figure("p5-04-ladder-of-weakness", size=(FULL, H), kind="graph",
        alt="A graph with the number of steps from 1 to 4 across and the area of the band upwards in powers of ten from 10 to the minus 24 to 10 to the minus 17. The four points fall steeply. Between them stand the factors 41, 130 and 260. Over the points stand the places 2886, 5668, 8347 and 10,923 per centimetre.")
def draw(c):
    page(c, FULL, H)
    area, place = areas("HCl"), places("HCl")
    f = Frame(c, (0.6, 4.9), (-24.4, -16.3), (1.9, 1.2, 12.9, 6.2))
    across(c, f, (1, 2, 3, 4), "steps at once")
    c.segment(f(0.6, -24.4), f(0.6, -16.6), width=0.9)
    for t in range(-24, -16, 2):
        c.segment(f(0.6, t), f(4.9, t), color="light", width=0.6)
        c.tick(f(0.6, t), (1, 0))
        say(c, *(f(0.6, t) - (0.12, 0)), f"$10^{{{t}}}$", pos="left")
    upright(c, f, (), "area of the band, cm per molecule")
    pts = [(n + 1, math.log10(a)) for n, a in enumerate(area)]
    for k, (p, q) in enumerate(pairwise(pts)):
        c.segment(f(*p), f(*q), color=GREY, width=1.0, dash="dashed")
        words = ("41 times weaker", "130 times weaker", "260 times weaker")[k]
        assert abs(area[k] / area[k + 1] / (41, 130, 260)[k] - 1) < 0.03
        say(c, *(f((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) + (0.25, 0.22)), words, color=GREY)
    for p, w in zip(pts, place, strict=True):
        c.circle(f(*p), 0.11, color=SHAKE, width=0.5, fill=SHAKE, layer=MARK)
        text = f"{w:,.0f} cm⁻¹" if w > 9999 else f"{w:.0f} cm⁻¹"
        at = f(*p) - (0.2, 0.34) if p[0] > 1 else f(*p) + (0, 0.34)
        say(c, *at, text, pos="left" if p[0] > 1 else "center", color=SHAKE)
    says(c, 6.4, 0.25, "calculated from the list of ExoMol")
