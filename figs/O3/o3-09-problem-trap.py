"""O3, Chapter 9, fig:cuh-problem-trap. Two helpers with two complexes each, all heights from one zero."""

from _o3_09 import A_INK, B_INK, R, hills, level, model, page, say

from chb.figlib import FULL, figure


@figure("o3-09-problem-trap", size=(FULL, 3.0), kind="energy-profile",
        alt="Two energy curves with one zero, the free helper and the free alkene. Helper 1: complex X at minus 6 with a pass at 72, "
            "complex Y at minus 2 with a pass at 64. Helper 2: complex X at minus 20 with a pass at 68, complex Y at minus 16 with a pass "
            "at 60.")
def views(c):
    page(c, FULL, 3.0)
    for k, (vx, vy, tx, ty) in enumerate(((-6, -2, 72, 64), (-20, -16, 68, 60))):
        x = 0.55 + 6.75 * k
        f = hills(c, (x, 1.0, x + 5.8, 6.2), vx, vy, 28, tx, ty, -50, 80, names=(f"X, ${vx}$", f"Y, ${vy}$", "S", "R"), width=1.7)
        level(c, tuple(f(0, 0)), tuple(f(10.4, 0)))
        say(c, x + 2.9, 7.2, f"helper {k + 1}")
        say(c, f(2, 0)[0], f(0, tx)[1] + 0.3, str(tx), color=A_INK)
        say(c, f(8.4, 0)[0], f(0, ty)[1] + 0.3, str(ty), color=B_INK)
        say(c, f(5.2, 0)[0], f(0, 28)[1] + 0.3, "door", color="mutedtext")
        if k == 0:
            say(c, x - 0.1, f(0, 0)[1] + 0.02, "0", pos="left", color="mutedtext")
    say(c, 0.5, 0.3, "0: free helper and free alkene", pos="right", color="mutedtext")
    model(c, 13.3, 0.3)
