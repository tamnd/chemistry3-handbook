"""P5, Chapter 2, fig:jmp-stick-steps. The state with J = 0 times the cosine is a state with J = 1, and the doors of the stick."""

from _p5_02 import (
    FULL,
    GREY,
    MINUS,
    PLUS,
    TURN,
    WRONG,
    figure,
    math,
    page,
    say,
    says,
    tint,
)
from chb.figlib import BACK

H = 2.5


def ball(c, x, y, r, kind):
    """A ball that shows the sign of a function of the direction: "same", or plus above and minus below."""
    if kind == "same":
        c.circle((x, y), r, color="ink", width=1.0, fill=tint(PLUS, 0.6), layer=BACK)
        say(c, x, y, "$+$", pos="center", color=PLUS, size="Large")
        return
    for a0, colour, s, word in ((0, PLUS, 1, "$+$"), (180, MINUS, -1, "$-$")):
        c.path([(x + r * math.cos(math.radians(a0 + 5 * k)), y + r * math.sin(math.radians(a0 + 5 * k))) for k in range(37)], closed=True, color=colour, width=0,
               fill=tint(colour, 0.6), layer=BACK)
        say(c, x, y + s * 0.5 * r, word, pos="center", color=colour, size="Large")
    c.circle((x, y), r, color="ink", width=1.0)
    c.segment((x - r, y), (x + r, y), color=GREY, width=0.9, dash="dashed")


@figure("p5-02-stick-joins-neighbours", size=(FULL, H), kind="drawing",
        alt="Left: a ball with plus everywhere, times a ball with plus above and minus below, equals a ball with plus above and minus below. Right: the levels 0 to 4 of the turning stick with growing distances, and arrows with two heads only between neighbours.")
def draw(c):
    page(c, FULL, H)
    for x, kind, name in ((1.05, "same", "$J = 0$"), (3.65, "cos", r"$\cos\theta$"), (6.25, "cos", "$J = 1$")):
        ball(c, x, 3.4, 0.9, kind)
        say(c, x, 1.95, name, pos="center", size="normalsize")
    say(c, 2.35, 3.4, "×", pos="center", size="Large")
    say(c, 4.95, 3.4, "=", pos="center", size="Large")
    x0, x1 = 8.7, 12.2
    ys = [1.05 + 0.235 * j * (j + 1) for j in range(5)]
    for j, y in enumerate(ys):
        c.segment((x0, y), (x1, y), width=1.6)
        say(c, x1 + 0.15, y, f"${j}$", size="normalsize")
        if j:
            c.arrow((x0 + 0.35 + 0.35 * j, ys[j - 1] + 0.03), (x0 + 0.35 + 0.35 * j, y - 0.03), color=TURN, width=1.4, both=True)
    c.arrow((x0 + 2.4, ys[1] + 0.04), (x0 + 2.4, ys[3] - 0.04), color=GREY, width=1.1, dash="dotted", both=True)
    m = (ys[1] + ys[2]) / 2 + 0.05
    c.segment((x0 + 2.22, m - 0.18), (x0 + 2.58, m + 0.18), color=WRONG, width=1.7)
    c.segment((x0 + 2.22, m + 0.18), (x0 + 2.58, m - 0.18), color=WRONG, width=1.7)
    say(c, x0 + 0.35, ys[3] + 0.9, "open", color=TURN)
    say(c, x0 + 2.65, ys[2] + 0.55, "closed", color=WRONG)
    say(c, 0.15, 4.75, "seen from the side, with the field up and down", color="mutedtext")
    says(c, 13.3, 0.3, "drawn from the formulas")
