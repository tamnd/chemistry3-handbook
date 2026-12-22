"""F1, Chapter 2, fig:lgs-half-lives. Thirty-two atoms, halved five times."""

from _f1_02 import GREEN, RED

from chb.figlib import FULL, figure


@figure("f1-02-half-lives", size=(FULL, 1.75), kind="drawing",
        alt="Six groups of 32 places, 4 across and 8 high, at 0 to 5 half-lives. The first has 32 full dots, then 16, 8, 4, 2 and 1. The "
            "atoms that have decayed are drawn as empty rings.")
def half_lives(c):
    for n in range(6):
        left, x = 32 >> n, 3.75 * n
        seen = 0
        for i in range(32):
            full = i < left
            seen += full
            c.circle((x + 0.55 * (i % 4), 1.2 + 0.55 * (i // 4)), 0.19, fill=GREEN if full else "white", color=GREEN if full else "muted",
                     width=0.6)
        assert seen == left == 32 * 0.5 ** n
        c.label((x + 0.82, 6.0), str(left), pos="center", color=GREEN)
        c.label((x + 0.82, 0.2), str(n), pos="center")
        if n < 5:
            c.arrow((x + 2.0, 3.1), (x + 3.3, 3.1), color=RED, width=1.0)
    c.text((-0.6, 6.0), "left", pos="left", gap=0)
    c.text((-0.6, 0.2), "half-lives", pos="left", gap=0)
