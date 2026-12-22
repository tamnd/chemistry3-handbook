"""P1, Chapter 5, fig:lin-problem-ladder. The levels of an invented atom, for a problem."""

from chb.figlib import WIDE, figure

LEVELS = (-7.2, -5.1, -2.5, -1.5)                    # eV, made up


@figure("p1-05-problem-ladder", size=(WIDE, 2.5), kind="energy-profile",
        alt="Four levels of an invented atom beside a scale in electronvolts: minus 7.2, minus 5.1, minus 2.5 and minus 1.5. A "
            "dashed line at zero is marked as the free electron at rest.")
def problem_ladder(c):
    k = 0.6

    def y(e):
        return k * (e + 8)

    c.arrow((1.0, 0), (1.0, y(0.8)), color="ink", width=0.8)
    c.text((1.0, y(0.8)), "energy in eV", pos="right", gap=5)
    for e in range(-8, 1, 2):
        c.segment((0.92, y(e)), (1.0, y(e)), color="ink", width=0.6)
        c.text((0.92, y(e)), f"{e}".replace("-", "−"), pos="left", gap=3, size="footnotesize")
    for i, e in enumerate(LEVELS):
        c.segment((3.0, y(e)), (7.4, y(e)), color="accent", width=1.6)
        c.text((3.0, y(e)), f"level {i + 1}", pos="left", gap=5, size="footnotesize")
        c.text((7.4, y(e)), f"{e:.1f}".replace("-", "−"), pos="right", gap=5, size="footnotesize")
    c.segment((3.0, y(0)), (7.4, y(0)), color="muted", width=0.9, dash="dashed")
    c.text((7.4, y(0)), "a free electron at rest", pos="right", gap=5, size="footnotesize")
