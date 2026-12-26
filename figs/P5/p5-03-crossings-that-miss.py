"""P5, Chapter 3, fig:rgd-crossings. Four crossings, enlarged: each curve minus the curve of the common molecule."""

from _p5_03 import COMMON, FULL, JUMP, SHAKE, TURN, Frame, figure, page, pair_curve, say, says

H = 2.6
ROWS = ((("O", "C", "34S"), "³⁴S", SHAKE, "dashed", 116.289), (("O", "13C", "S"), "¹³C", JUMP, "dotted", 116.289), (("O", "C", "33S"), "³³S", "#1D4ED8", "dash dot", 116.311),
        (("18O", "C", "S"), "¹⁸O", "#92400E", "solid", 115.511))


@figure("p5-03-crossings-that-miss", size=(FULL, H), kind="graph",
        alt="Four curves cross a level line, the curve of the common molecule. The picture goes from 115 to 117 picometres of the O-C length. The curves with sulfur-34, carbon-13 and sulfur-33 cross the line close together near 116.3. The curve with oxygen-18 falls and crosses it at 115.5.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (115, 117), (-15, 15), (1.3, 1.2, 12.0, 5.5))
    f.axes("", "", xticks=(115, 115.5, 116, 116.5, 117), yticks=(-10, 0, 10), over=(0.25, 0.25))
    c.segment(f(115, 0), f(117, 0), color=TURN, width=1.8)
    say(c, *(f(115.03, 0) + (0, 0.25)), "common", color=TURN)
    xs = [115 + 0.01 * k for k in range(201)]
    for row, name, colour, dash, cross in ROWS:
        ys = [1000 * (pair_curve(row, x) - pair_curve(COMMON, x)) for x in xs]
        keep = [(x, y) for x, y in zip(xs, ys) if abs(y) <= 15]
        f.curve(([x for x, _ in keep], [y for _, y in keep]), color=colour, width=1.4, dash=dash)
        assert abs(pair_curve(row, cross) - pair_curve(COMMON, cross)) < 1e-4
        c.circle(f(cross, 0), 0.08, fill="ink", color="ink")
        x, y = keep[-1]
        if name == "¹⁸O":
            say(c, *(f(115.12, 11.5) + (0.15, 0)), name, color=colour, size="normalsize")
        else:
            say(c, *(f(x, y) + (0.15, 0)), name, color=colour, size="normalsize")
    say(c, *(f(115.511, 0) + (0.12, 0.28)), "115.51")
    say(c, *(f(116.289, 0) + (0.05, -0.5)), "116.29 to 116.31")
    say(c, 0.1, 6.2, "C-S minus the curve of the common molecule, thousandths of a pm", color="mutedtext")
    say(c, 13.2, 0.5, "O-C, pm", pos="left", color="mutedtext")
    says(c, 1.3, 0.3, "calculated from five constants", pos="right")
