"""Q2, Chapter 6, fig:ens-summary. The staircase with a formula on each step."""

from _q2_06 import FLY, FULL, GREY, HYBRID, SHAKE, SMALL, TURN, figure, page, stair, words

H = 2.95


@figure("q2-06-summary-staircase", size=(FULL, H), kind="drawing",
        alt="Stairs from left to right. From E a step goes up by the zero-point energy to E0, a step up by the heat, a step up by RT to H, and a long step down by T times S to G. Under the stairs stands what each step needs: "
            "the waves, the waves and the temperature, the temperature, and mass, shape and waves.")
def f(c):
    page(c, H)
    h = (3.6, 4.9, 5.6, 6.1, 1.9)
    x = (0.4, 3.0, 5.6, 8.2, 10.8)
    for i, (color, s, need) in enumerate(((SHAKE, r"$\frac12hc\sum\tilde\nu$", "waves"), (TURN, "heat", "waves, $T$"), (FLY, "$RT$", "$T$"), (HYBRID, "$TS$", "mass, shape, waves"))):
        stair(c, x[i] + 1.0, x[i + 1] + 0.05, h[i], h[i + 1], color)
        words(c, (x[i] + x[i + 1]) / 2 + 0.75, (h[i] + h[i + 1]) / 2, s, pos="right", color=color)
        words(c, x[i] + 1.75, 1.25, need, size=SMALL, color=color)
    for i, s in enumerate(("$E$", "$E_0$", "", "$H$", "$G$")):
        c.segment((x[i], h[i]), (x[i] + 1.05, h[i]), width=2.2)
        if s:
            words(c, x[i] + 0.5, h[i] + (0.35 if i != 4 else -0.4), s)
    words(c, 0.4, 1.25, "needs:", pos="right", size=SMALL, color=GREY)
    words(c, 6.73, 0.4, "the heights are a model; for a real molecule the program prints them", size=SMALL, color=GREY)
