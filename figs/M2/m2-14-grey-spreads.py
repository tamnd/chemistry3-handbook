"""M2, Chapter 14, fig:flp-spreads. The share of grey tin against time in a model in which grey makes grey, with three seeds, and a plate at three times.
The rate is chosen so that 5 percent are grey after three weeks and 95 percent after six, as in the report of Illes and others."""

import random

from _m2_14 import COLD, FULL, HOT, PALE, figure, math, np, page, pl, say, tint

RATE = math.log(19) / 1.5                                                # per week
SEED = 1 / (1 + math.exp(4.5 * RATE))
assert abs(RATE - 1.963) < 1e-3 and abs(SEED - 1.46e-4) < 1e-6


def share(t, seed):
    return 1 / (1 + (1 / seed - 1) * math.exp(-RATE * t))


def spots():
    """Places of grey spots that grow, each one from its own start. Grey share of the plate at each time is close to the curve."""
    r = random.Random(4)
    return [(r.random(), r.random(), r.uniform(0, 1.0)) for _ in range(12)]


@figure("m2-14-grey-spreads", size=(FULL, 2.7), kind="graph",
        alt="Left, the share of grey tin against time in weeks. Each curve is flat at first, then steep, then flat again at 100 percent. With a tenth of the seed the same curve comes 1.2 weeks later, "
            "with a hundredth 2.3 weeks later. Right, a plate with a few grey spots after three weeks, half grey after four and a half, and all grey after six.")
def spreads(c):
    page(c, FULL, 2.7)
    f = pl.Frame(c, (0, 12), (0, 100), box=(1.5, 1.5, 7.9, 6.0))
    f.axes(x="", y="", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[0, 50, 100], grid=False)
    say(c, 4.7, 0.45, "time (weeks)")
    say(c, 0.4, 6.45, r"share of grey tin (\%)", pos="right")
    for part, ink, width in ((1, COLD, 2.2), (0.1, "#4F7BE0", 1.6), (0.01, "#8FAAEC", 1.6)):
        c.path([f(t, 100 * share(t, SEED * part)) for t in np.linspace(0, 12, 241)], color=ink, width=width)
    say(c, *f(3.95, 80), "with a seed", pos="left", color=COLD)
    say(c, 5.45, 2.9, "then a tenth and", "a hundredth of it", pos="right", color=PALE)
    side, n = 1.65, 15
    for y, t, name in ((4.75, 3, "3 weeks"), (2.7, 4.5, "4.5 weeks"), (0.65, 6, "6 weeks")):
        x, want = 9.0, share(t, SEED)
        far = {(i, j): min(math.hypot((i + 0.5) / n - a, (j + 0.5) / n - b) + 0.12 * w for a, b, w in spots()) for i in range(n) for j in range(n)}
        grey = set(sorted(far, key=far.get)[:round(want * n * n)])
        for i, j in far:
            u, v, e = x + side * i / n, y + side * j / n, side / n
            c.polygon([(u, v), (u + e, v), (u + e, v + e), (u, v + e)], color="white", width=0.4, fill=tint(COLD, 0.25) if (i, j) in grey else tint(HOT, 0.72))
        say(c, x + side + 0.25, y + side / 2, name, f"{100 * want:.0f}" + r"\% grey", pos="right")
