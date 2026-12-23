"""P4, Chapter 12, fig:cro-problem-glue. The constant of an invented glue that gets ten times as thick with each tenth."""

from _p4_12 import FULL, HIDDEN, frame, limit, page, whole

from chb.figlib import figure

ACT_GLUE = 10.0


def share(x):
    return whole(ACT_GLUE, limit(10 * 10 ** (10 * x))) / whole(ACT_GLUE, limit(10))


@figure("p4-12-problem-glue-that-thickens", size=(FULL, 2.4), kind="graph",
        alt="A curve that stays at 1 until about 35 percent has hardened, falls through one half at 48 percent, and is close to zero from 65 percent on.")
def glue(c):
    page(c, FULL, 2.4)
    f = frame(c, (0, 100), (0, 1.1), (1.7, 1.1, 12.6, 5.4))
    f.axes(r"\text{hardened}", "k/k_1", r"\%", "", xticks=(0, 20, 40, 60, 80, 100), yticks=(0, 0.5, 1), yticklabels=["0", "0.5", "1"])
    f.curve(lambda x: share(x / 100), 0, 100, color=HIDDEN, width=2.2)
    half = next(x for x in range(100) if share(x / 100) < 0.5)
    assert half in (48, 49) and abs(share(0.7) - 0.0066) < 0.0002, (half, share(0.7))
    c.text(tuple(f(20, 1)), "the act sets the rate", pos="below", gap=6)
    c.text(tuple(f(80, 0)), "the way sets the rate", pos="above", gap=8)
