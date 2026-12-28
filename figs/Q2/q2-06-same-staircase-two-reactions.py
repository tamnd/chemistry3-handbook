"""Q2, Chapter 6, fig:ens-two-staircases. Heat and entropy of the shift, where the number of molecules stays, and of the making of ammonia, from tables."""

from _q2_06 import FLY, FULL, GREY, HYBRID, SMALL, TURN, figure, graph, page, rect, words

H = 3.1
SHIFT = (-393.51 + 110.53 + 241.826, 213.785 + 130.680 - 197.660 - 188.835)          # kJ/mol and J/(mol K), refs/cox1989
AMMONIA = (2 * -45.94, 2 * 192.77 - 191.609 - 3 * 130.680)
TWO = ((SHIFT, r"CO + H$_2$O $\to$ CO$_2$ + H$_2$", "two molecules on both sides"), (AMMONIA, r"N$_2$ + 3 H$_2$ $\to$ 2 NH$_3$", "four molecules become two"))
STEPS = [(h, -298.15 * s / 1000, h - 298.15 * s / 1000) for (h, s), *_ in TWO]
assert [[f"{v:.1f}" for v in x] for x in STEPS] == [["-41.2", "12.5", "-28.6"], ["-91.9", "59.1", "-32.8"]], STEPS


@figure("q2-06-same-staircase-two-reactions", size=(FULL, H), kind="graph",
        alt="Two bar charts in kilojoules per mole. Left the water-gas shift, two molecules on both sides: an empty place for Delta E, Delta H minus 41.2, minus T Delta S plus 12.5, Delta G minus 28.6. "
            "Right the making of ammonia, four molecules become two: an empty place for Delta E, Delta H minus 91.9, minus T Delta S plus 59.1, Delta G minus 32.8.")
def f(c):
    page(c, H)
    for i, (v3, (_, name, note)) in enumerate(zip(STEPS, TWO, strict=True)):
        x0 = 1.3 + 6.4 * i
        g = graph(c, (x0, 1.5, x0 + 5.4, 6.2), (0, 4.9), (-118, 75), [], [-100, -50, 0, 50], "", "")
        c.segment(g(0, 0), g(4.9, 0), width=0.9)
        a, b = g(0.35, 0), g(1.2, 32)
        c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color=GREY, width=0.8, dash="dashed")
        words(c, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, "open", size=SMALL, color=GREY)
        words(c, (a[0] + b[0]) / 2, 1.1, r"$\Delta E$", size=SMALL, color=GREY)
        for j, (label, v, color) in enumerate(((r"$\Delta H$", v3[0], TURN), (r"$-T\Delta S$", v3[1], HYBRID), (r"$\Delta G$", v3[2], FLY))):
            a, b = g(1.45 + 1.1 * j, 0), g(1.45 + 1.1 * j + 0.85, v)
            rect(c, a[0], min(a[1], b[1]), b[0], max(a[1], b[1]), color=color, fill=color, k=0.65, width=0.7)
            words(c, (a[0] + b[0]) / 2, b[1] + (0.22 if v >= 0 else -0.24), f"{v:.1f}".replace("-", "$-$"), size=SMALL, color=color)
            words(c, (a[0] + b[0]) / 2, 1.1, label, size=SMALL, color=color)
        words(c, x0 + 2.7, 6.9, name)
        words(c, x0 + 2.7, 6.48, note, size=SMALL, color=GREY)
    words(c, 0.2, 7.3, "kJ/mol", pos="right", size=SMALL)
    words(c, 6.73, 0.4, "298.15 K and 1 bar, from measured heats and tables of entropies", size=SMALL, color=GREY)
