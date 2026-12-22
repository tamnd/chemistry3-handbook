"""F3, Chapter 11, fig:man-score. The scores of the eleven laboratories for the iodine."""

from _f3_11 import IN, OUT, SCORES, tint

from chb.figlib import FULL, figure


@figure("f3-11-score", size=(FULL, 2.6), kind="graph",
        alt="Eleven bars that start at zero. L137 goes up to 7.3. L139 and L103 go down to -2.8 and -2.6. The other eight stay between -1 and 2. "
            "Lines mark 2 and 3 on both sides.")
def score(c):
    def y(z):
        return 0.21 * z
    right = 5.75
    c.polygon([(0, y(-2)), (right, y(-2)), (right, y(2)), (0, y(2))], fill=tint("ink", 0.92), color=tint("ink", 0.92), width=0.2)
    for z in (-3, -2, 2, 3):
        c.segment((0, y(z)), (right, y(z)), color=OUT if abs(z) == 3 else "muted", width=0.8, dash="dashed")
    c.segment((0, y(0)), (right, y(0)), width=0.6)
    c.segment((0, y(-4)), (0, y(8)), width=0.6)
    for t in (-3, -2, 0, 2, 3, 6):
        c.tick((0, y(t)), direction=(1, 0))
        c.label((0, y(t)), str(t), pos="left", size="footnotesize", tick=True, gap=3)
    c.label((0, y(8)), "z", pos="above", gap=3)
    for k, (name, z) in enumerate(sorted(SCORES.items(), key=lambda p: p[1])):
        x = 0.35 + 0.51 * k
        color = OUT if abs(z) > 2 else IN
        c.polygon([(x - 0.14, y(0)), (x + 0.14, y(0)), (x + 0.14, y(z)), (x - 0.14, y(z))], fill=tint(color, 0.4), color=color, width=0.6)
        c.label((x, y(max(z, 0))), f"{z:.1f}", pos="above", size="footnotesize", gap=3, color=color)
        c.text((x, y(-4) - 0.1), name, pos="center", size="footnotesize")
    c.text((0.1, y(3)), "above 3 or below −3: look for the cause", pos="above right", gap=2, size="footnotesize", color=OUT)
