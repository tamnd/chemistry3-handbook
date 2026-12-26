"""P5, Chapter 8, fig:fcp-slide. Three positions of the moving figure: the upper valley, the weights, and their sum."""

from _p5_08 import FULL, GREY, JUMP, TURN, Frame, W, figure, np, page, say, says, spring, tint, weight

H = 2.9


@figure("p5-08-slide-the-valley", size=(FULL, H), kind="graph",
        alt="Three positions of the upper valley over the same lower valley: three sigma to the left, one sigma to the right, and four and a half sigma to the right. Below each are the weights of the bands. To the left by three sigma the mean is 2.25 steps, to the right by one sigma it is 0.25, and by four and a half it is about 5. The counter for the sum shows 1.00 each time.")
def draw(c):
    page(c, FULL, H)
    for k, d in enumerate((-3, 1, 4.5)):
        left = 0.35 + 4.4 * k
        middle = left + 1.9
        s, step = 0.25, 0.27
        x = np.linspace(-3.6, 3.6, 120)
        c.path([(middle + s * a, 3.05 + step * a * a / 4) for a in x], width=1.2)
        c.path([(middle + s * a, 3.05 + step / 2 + 1.3 * b) for a, b in zip(x, spring(0, x) ** 2, strict=True)], closed=True, color=TURN, width=0.9, fill=tint(TURN, 0.65))
        a0, a1 = max(-5.0, -7.4 - d), min(5.0, 8.3 - d)
        x = np.linspace(a0, a1, 160)
        c.path([(middle + s * (a + d), 4.6 + step * a * a / 4) for a in x], color=JUMP, width=1.4)
        c.segment((middle, 4.35), (middle, 6.5), color=GREY, width=0.7, dash="dashed")
        end = 4.6 + step * d * d / 4
        c.circle((middle, end), 0.08, color=JUMP, width=0.5, fill=JUMP)
        c.arrow((middle, 4.4), (middle + s * d, 4.4), width=1.2)
        words = f"{abs(d):g}" if abs(d) != 1 else ""
        say(c, left + 2.0, 7.0, f"to the {'left' if d < 0 else 'right'} by ${words}\\sigma$", pos="center")
        g = Frame(c, (-0.6, 12.6), (0, 0.85), (left, 0.95, left + 4.0, 2.55))
        c.segment(g(-0.6, 0), g(12.6, 0), width=0.9)
        m = d * d / 4
        for v in range(13):
            if weight(v, m) > 0.003:
                c.segment(g(v, 0), g(v, weight(v, m)), color=JUMP, width=2.6)
        for v in (0, 5, 10):
            say(c, float(g(v, 0)[0]), 0.7, str(v), pos="center", size="footnotesize")
        say(c, left + 4.0, 2.35, "sum 1.00", pos="left")
        say(c, left + 4.0, 1.93, f"mean {m:.2f}", pos="left", color="mutedtext")
    say(c, 0.35, 0.25, "step $v'$ of the upper state", color="mutedtext")
    says(c, W - 0.3, 0.25, "computed for a model")
