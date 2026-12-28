"""Q2, Chapter 6, fig:ens-staircase. The steps from E to G for one mole of water vapour, to scale."""

from _q2_06 import FLY, FULL, GREY, HYBRID, SHAKE, SMALL, TURN, figure, graph, lifted, page, stair, words
from _q2_06_gases import climb

H = 3.0
W = climb("water")
STEPS = ((W["zero"], SHAKE, "zero point"), (W["heat"], TURN, "heat"), (W["push"], FLY, "$pV$"), (-298.15 * W["S"] / 1000, HYBRID, "$-TS$"))
assert [f"{s[0]:.1f}" for s in STEPS] == ["53.9", "7.4", "2.5", "-56.3"], STEPS


@figure("q2-06-staircase-from-e-to-g", size=(FULL, H), kind="graph",
        alt="A staircase with four steps for one mole of water vapour, in kilojoules per mole above the bottom of the valley. From E up by 53.9 to E zero, the zero-point energy. Up by 7.4, the heat. Up by 2.5, p times V, to H at 63.8. "
            "Then down by 56.3, the step minus T times S, to G at 7.5.")
def f(c):
    page(c, H)
    g = graph(c, (1.3, 1.2, 12.9, 6.6), (0, 11.6), (0, 80), [], [0, 20, 40, 60, 80], "", "kJ/mol above the bottom of the valley")
    y, x = 0.0, 0.2
    for i, s in enumerate(("$E$", "$E_0$", "", "$H$", "$G$")):
        c.segment(g(x, y), g(x + 0.9, y), width=2.2)
        if s:
            words(c, g(x + 0.45, 0)[0], g(0, y)[1] + 0.33, s)
        if i < 4:
            v, color, name = STEPS[i]
            a, b = g(x + 0.9, y), g(x + 2.35, y + v)
            stair(c, a[0], b[0], a[1], b[1], color)
            words(c, (a[0] + b[0]) / 2, min(a[1], b[1]) - 0.35 if i else (a[1] + b[1]) / 2, "" if i in (0, 3) else f"{v:+.1f}".replace("-", "$-$"), size=SMALL, color=color)
            if i in (0, 3):
                lifted(c, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, f"{v:+.1f}".replace("-", "$-$"), color=color, w=0.5)
            words(c, (a[0] + b[0]) / 2, 0.8, name, color=color)
            y += v
            x += 2.35
    words(c, 6.73, 0.25, "one mole of water vapour at 298.15 K and 1 bar, from measured bands and constants of turning", size=SMALL, color=GREY)
