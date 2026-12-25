"""P5, Chapter 1, fig:wlt-called-over-free. Called light for each photon of free light, at 298 K."""

from _p5_01 import FULL, JUMP, MARK, SHAKE, TURN, Frame, base, called, figure, heat, math, page, say, says

H = 3.0
DOTS = ((3.845, TURN, "53", "turning of CO"), (667.4, SHAKE, "0.042", "bend of CO₂"))


@figure("p5-01-called-over-free", size=(FULL, H), kind="graph",
        alt="A falling curve with steps of ten on both axes. At 1 wave for each centimetre there are about 200 called photons for each free one, at 3.8 there are 53, at 144 there is one, at 667 there is 0.04, and near 2400 there is one in 100,000.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 3.45), (-5, 2.5), (1.5, 1.2, 12.9, 6.7))
    f.axes("", "", xticks=(), yticks=(), over=(0.3, 0.2))
    for y, words in ((2, "100"), (0, "1"), (-2, "0.01"), (-4, "0.0001")):
        c.tick(f(0, y), (1, 0))
        say(c, *(f(0, y) - (0.12, 0)), words, pos="left", size="footnotesize")
    base(c, f, "", range(4), labels=("1", "10", "100", "1000"))
    say(c, 13.4, 0.35, r"distance of the two states, $\text{cm}^{-1}$", pos="left", color="mutedtext")
    say(c, 0.1, 7.15, "called photons for each free one", color="mutedtext")
    equal = heat() * math.log(2)
    assert abs(equal - 143.6) < 0.1 and abs(called(3.845) - 53.4) < 0.1 and abs(called(667.4) - 0.0415) < 1e-4
    c.segment(f(0, 0), f(math.log10(equal), 0), color="muted", width=0.8, dash="dashed")
    c.segment(f(math.log10(equal), -5), f(math.log10(equal), 0), color="muted", width=0.8, dash="dashed")
    say(c, *(f(math.log10(equal), -4.4) - (0.12, 0)), "equal at 144", pos="left", color="mutedtext")
    f.curve(lambda u: math.log10(called(10 ** u)), 0, 3.38, color=JUMP, width=1.8)
    for place, colour, number, words in DOTS:
        p = f(math.log10(place), math.log10(called(place)))
        c.circle(p, 0.1, color=colour, width=0.5, fill=colour, layer=MARK)
        say(c, p[0] + (0.2 if place < 10 else -0.2), p[1] + (0.3 if place < 10 else 0.7), f"{words}: {number}", color=colour)
    says(c, 12.9, 6.9, "computed")
