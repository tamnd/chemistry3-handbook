"""P5, Chapter 8, fig:fcp-clouds. The lowest cloud of iodine and three states of the upper valley."""

from _p5_08 import BACK, FULL, GREY, JUMP, TURN, Frame, W, axes, figure, fine, hill, np, page, say, says, tint
from _p5_iodine import clouds

H = 3.35


@figure("p5-08-clouds-that-overlap", size=(FULL, H), kind="graph",
        alt="Four rows against the length of the bond from 240 to 360 picometres. At the bottom the lowest cloud, a narrow hill at 267 picometres. Above it the upper states 0, 5 and 20. State 0 is a hill at 302 and does not reach the old cloud. State 5 begins at 280. State 20 has many waves and begins at 266, so it lies partly over the old cloud.")
def draw(c):
    page(c, FULL, H)
    d = clouds()
    r = d["distance_pm"]
    x0, x1 = 2.9, 12.9
    f = Frame(c, (240, 380), (0, 1), (x0, 1.2, x1, 8.0))
    a, b = f(259.6, 0)[0], f(273.6, 0)[0]
    c.polygon([(a, 1.2), (b, 1.2), (b, 8.0), (a, 8.0)], color=None, width=0, fill=tint(TURN, 0.87), layer=BACK)
    keep = (r >= 240) & (r <= 380)
    for k, (name, colour, words, note) in enumerate((("lower_0", TURN, "the old cloud", "$v'' = 0$"), ("upper_0", JUMP, "far outside", "$v' = 0$"),
                                                     ("upper_5", JUMP, "still too short", "$v' = 5$"), ("upper_20", JUMP, "they meet", "$v' = 20$"))):
        y = 1.75 + 1.75 * k if k else 1.35
        g = Frame(c, (240, 380), (0, 1), (x0, y, x1, y + 1))
        c.segment((x0, y), (x1, y), color=GREY, width=0.6)
        size = 1.15 / abs(d[name]).max() * (1 if k < 1 else 0.62)
        xs, u = fine(r[keep], d[name][keep] * size)
        if k:
            c.path([g(p, q) for p, q in zip(xs, u, strict=True)], color=colour, width=1.2)
        else:
            hill(c, g, xs, u, colour, 0.6)
        say(c, 2.7, y + 0.42, note, pos="left", color=colour)
        say(c, 2.7, y, words, pos="left", color="mutedtext")
    axes(c, f, (260, 280, 300, 320, 340, 360, 380), left=False)
    say(c, 12.9, 0.45, "length of the bond in pm", pos="left", color="mutedtext")
    says(c, 5.6, 0.3, "computed for iodine")
