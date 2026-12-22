"""F3, Chapter 3, fig:sca-balance-point. The mean is the place where the ruler with the readings balances."""

from _f3_03 import FIVE, MEAN, READ, mean, percent, tint

from chb.figlib import FULL, figure

X0, STEP = 0.0, 0.62                 # cm, and cm for 0.001 percent
MOVED = [69, 81, 68, 71, 66]
assert mean(FIVE) == 69 and mean(MOVED) == 71


def beam(c, y, values, moved=None):
    def x(v):
        return X0 + STEP * (v - 64)
    c.polygon([(x(64), y), (x(83), y), (x(83), y + 0.22), (x(64), y + 0.22)], fill=tint("ink", 0.88), width=0.6)
    for t in range(64, 84):
        c.segment((x(t), y + 0.22), (x(t), y + (0.1 if t % 4 else 0.02)), width=0.4)
    piled = {}
    for v in sorted(values):
        n = piled[v] = piled.get(v, 0) + 1
        far = v == moved
        c.rounded_rect(x(v) - 0.24, y + 0.22 + 0.42 * (n - 1), x(v) + 0.24, y + 0.2 + 0.42 * n, 0.05, width=0.7,
                       color=READ, fill="white" if far else tint(READ, 0.45))
    m = mean(values)
    c.polygon([(x(m), y), (x(m) - 0.3, y - 0.5), (x(m) + 0.3, y - 0.5)], fill=MEAN, color=MEAN, width=0.5)
    c.text((x(m) + 0.42, y - 0.36), f"mean {percent(m)}", pos="right", gap=0, color=MEAN)
    for t in (64, 68, 72, 76, 80):
        if not -1.5 < t - m < 4:
            c.label((x(t), y), percent(t), pos="below", size="footnotesize", tick=True, gap=3)
    return x


@figure("f3-03-balance-point", size=(FULL, 2.3), kind="drawing",
        alt="A ruler from 0.064 to 0.083 percent with five equal weights on it, at 0.066, 0.068, 0.069 and two at 0.071. It "
            "balances on a knife edge at the mean, 0.069. Below, one of the weights at 0.071 has moved out to 0.081, "
            "and the knife edge has moved to 0.071 to keep the balance.")
def balance_point(c):
    beam(c, 2.4, FIVE)
    x = beam(c, 0, MOVED, moved=81)
    c.arrow((x(71) + 0.35, 1.35), (x(81), 1.35), color="muted", width=0.7)
    c.path([(x(81), 1.35), (x(81), 0.72)], color="muted", width=0.7, dash="dashed")
    c.text((x(76), 1.38), "moved by 0.010", pos="above", gap=2, color="muted")
