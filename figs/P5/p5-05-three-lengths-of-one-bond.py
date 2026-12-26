"""P5, Chapter 5, fig:hcl-lengths. The valley near its floor, and the three lengths on an enlarged axis."""

from _p5_05 import FULL, LIGHT, MR, PAIRS, SHAKE, TURN, Frame, base, figure, length, math, page, say, says

H = 3.3
ONE = PAIRS["HCl"]
DEEP = ONE.we ** 2 / (4 * ONE.wexe)                                  # the depth and the width of the Morse curve
A = ONE.we / (2 * math.sqrt(DEEP)) / math.sqrt(16.857629 / ONE.mr)     # for each angstrom; 16.857629 is hbar^2/2 for one u


def valley(pm):
    """The Morse curve in thousands of waves for each centimetre."""
    return DEEP * (1 - math.exp(-A * (pm - ONE.re) / 100)) ** 2 / 1000


@figure("p5-05-three-lengths-of-one-bond", size=(FULL, H), kind="energy-profile",
        alt="Left, the valley of hydrogen chloride near its floor between 105 and 165 picometres, steeper on the left side than on the right, with the two lowest levels of shaking. Right, an axis of length from 127 to 131 picometres with three marks: 127.46 for the floor of the valley, 128.39 for the state v = 0 and 130.29 for the state v = 1.")
def draw(c):
    page(c, FULL, H)
    e = 1.5 * LIGHT[1] - 0.5 * LIGHT[2]
    at = [length(MR[0], b) for b in (e, LIGHT[1], LIGHT[2])]
    assert [f"{x:.2f}" for x in at] == ["127.46", "128.39", "130.29"]
    f = Frame(c, (100, 170), (0, 6.6), (0.7, 1.35, 6.2, 7.3))
    xs = [100 + 0.25 * k for k in range(281)]
    c.path([f(x, valley(x)) for x in xs if valley(x) <= 6.6], width=1.6)
    base(c, f, "length, pm", (110, 130, 150), over=0.2)
    c.arrow(f(100, 0), f(100, 6.6) + (0, 0.35), color="mutedtext", width=0.8)
    say(c, 0.85, 7.75, "energy", color="mutedtext")
    for v, colour in ((0, TURN), (1, SHAKE)):
        level = ONE.shaking(v) / 1000
        ins = [x for x in xs if valley(x) <= level]
        c.segment(f(ins[0], level), f(ins[-1], level), color=colour, width=1.6, dash="solid" if v == 0 else "dashed")
        say(c, *(f(ins[-1], level) + (0.15, -0.08)), f"$v = {v}$", color=colour)
    c.circle(f(ONE.re, 0), 0.07, color="ink", fill="ink")
    g = Frame(c, (127, 131), (0, 1), (7.4, 1.35, 12.6, 6.2))
    base(c, g, "length, pm", range(127, 132))
    for x, top, colour, dash, words, which in ((at[0], 0.95, "ink", "solid", r"$R_\mathrm{e}$", "the floor"), (at[1], 0.62, TURN, "solid", "$R_0$", "$v = 0$"),
                                               (at[2], 0.95, SHAKE, "dashed", "$R_1$", "$v = 1$")):
        c.segment(g(x, 0), g(x, top), color=colour, width=1.8, dash=dash)
        side = "left" if x > 130 else "right"
        z = -0.12 if side == "left" else 0.12
        for k, line in enumerate((words, f"{x:.2f}", which)):
            say(c, g(x, top)[0] + z, g(x, top)[1] - 0.15 - 0.45 * k, line, pos=side, color=colour)
    say(c, 7.4, 6.95, "the floor, seventeen times wider", color="mutedtext")
    assert round((5.2 / 4) / (5.5 / 70)) == 17
    says(c, 13.3, 0.25, "calculated from the lines and the constants")
