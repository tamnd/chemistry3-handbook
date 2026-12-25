"""P5, Chapter 3, fig:rgd-crossing. The pairs of lengths that two kinds of OCS allow, and the difference of the two curves."""

from _p5_03 import COMMON, FULL, GREY, SHAKE, TURN, Frame, figure, page, pair_curve, say, says

H = 2.7
HEAVY = ("O", "C", "34S")


@figure("p5-03-crossing-lines-of-ocs", size=(FULL, H), kind="graph",
        alt="Left, the C-S length against the O-C length from 100 to 130 picometres. The curves of the two molecules fall from 169 to 145 and lie on each other. Right, the second curve minus the first one, from minus 0.10 to 0.10 picometres. "
            "It rises and goes through zero at an O-C length of 116.3 picometres.")
def draw(c):
    page(c, FULL, H)
    xs = [100 + 0.5 * k for k in range(61)]
    a, b = [pair_curve(COMMON, x) for x in xs], [pair_curve(HEAVY, x) for x in xs]
    f = Frame(c, (100, 130), (140, 170), (0.95, 1.25, 5.75, 5.5))
    f.axes("", "", xticks=(100, 110, 120, 130), yticks=(140, 150, 160, 170), over=(0.2, 0.2))
    f.curve((xs, a), color=TURN, width=3.4)
    f.curve((xs, b), color=SHAKE, width=1.1, dash="dashed")
    c.circle(f(116.289, 155.964), 0.09, fill="ink", color="ink")
    say(c, 0.1, 6.35, "C-S, pm", color="mutedtext")
    say(c, 5.95, 0.6, "O-C, pm", pos="left", color="mutedtext")
    say(c, 2.9, 5.1, "common", color=TURN)
    say(c, 2.9, 4.65, "with ³⁴S, on top of it", color=SHAKE)
    g = Frame(c, (100, 130), (-0.1, 0.1), (8.3, 1.25, 12.9, 5.5))
    g.axes("", "", xticks=(100, 110, 120, 130), yticks=(-0.1, 0, 0.1), over=(0.2, 0.2))
    g.curve((xs, [q - p for p, q in zip(a, b)]), color=SHAKE, width=1.3, dash="dashed")
    c.segment(g(100, 0), g(130, 0), color=TURN, width=1.6)
    c.circle(g(116.289, 0), 0.09, fill="ink", color="ink")
    c.segment(g(116.289, 0), g(116.289, -0.1), color=GREY, width=0.8, dash="dashed")
    say(c, *(g(116.289, -0.082) + (0.1, 0)), "116.3")
    say(c, 7.2, 6.35, "with ³⁴S minus common, pm", color="mutedtext")
    say(c, 13.1, 0.6, "O-C, pm", pos="left", color="mutedtext")
    says(c, 0.1, 0.15, "calculated from two constants", pos="right")
