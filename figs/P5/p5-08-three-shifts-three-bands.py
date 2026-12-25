"""P5, Chapter 8, fig:fcp-three-shifts. Two equal springs with three shifts, and the row that belongs to each."""

from _p5_08 import FULL, GREY, JUMP, TURN, Frame, W, figure, math, np, page, say, says, spring, tint, weight

H = 3.4
STEP = 0.27


@figure("p5-08-three-shifts-three-bands", size=(FULL, H), kind="graph",
        alt="Three pairs of valleys. Left: the upper valley stands exactly above the lower one, the arrow lands on its floor, and there is one single band. Middle: a shift of two sigma, the arrow lands one step above the floor, and there are about four bands, the first two of the same size. Right: a shift of five sigma, the arrow lands high on the wall, and there is a long row with its top near the seventh band.")
def draw(c):
    page(c, FULL, H)
    for k, d in enumerate((0, 2, 5)):
        left = 0.35 + 4.4 * k
        middle = left + 1.35
        f = Frame(c, (0, 1), (0, 1), (middle, 0, middle + 0.29, STEP))      # sigma and steps in centimetres
        low, high = 3.35, 4.95
        x = np.linspace(-3.9, 3.9, 160)
        c.path([(middle + 0.29 * a, low + STEP * a * a / 4) for a in x], width=1.2)
        reach = 2 * math.sqrt(10.2)
        x = np.linspace(max(-4.4, -reach + d) - d, min(10.0, reach + d) - d, 200)
        c.path([(middle + 0.29 * (a + d), high + STEP * a * a / 4) for a in x], color=JUMP, width=1.2)
        for v in range(10):
            h = 2 * math.sqrt(v + 0.5)
            a, b = max(-4.4, d - h), min(10.0, d + h)
            y = high + STEP * (v + 0.5)
            c.segment((middle + 0.29 * a, y), (middle + 0.29 * b, y), color=tint(JUMP, 0.45), width=0.7)
        x = np.linspace(-3.4, 3.4, 120)
        base = low + STEP / 2
        c.path([(middle + 0.29 * a, base + 1.5 * b) for a, b in zip(x, spring(0, x) ** 2, strict=True)], closed=True, color=TURN, width=0.9, fill=tint(TURN, 0.65))
        end = high + STEP * max(d * d / 4, 0.5)
        c.arrow((middle, base), (middle, end), width=1.5)
        g = Frame(c, (-0.6, 12.6), (0, 1), (left, 1.05, left + 4.0, 2.75))
        c.segment(g(-0.6, 0), g(12.6, 0), width=0.9)
        for v in range(13):
            w = weight(v, d * d / 4) if d else float(v == 0)
            if w > 0.003:
                c.segment(g(v, 0), g(v, w), color=JUMP, width=2.6)
        for v in (0, 5, 10):
            say(c, float(g(v, 0)[0]), 0.78, str(v), pos="center", size="footnotesize")
        say(c, left + 2.0, 8.25, ("no shift", r"a shift of $2\sigma$", r"a shift of $5\sigma$")[k], pos="center")
        say(c, left + 4.0, 2.6, f"mean {('0', '1', '6.25')[k]}", pos="left", color="mutedtext")
    say(c, 0.35, 0.3, "step $v'$ of the upper state", color="mutedtext")
    says(c, W - 0.3, 0.3, "computed for a model")
