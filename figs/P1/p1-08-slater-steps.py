"""P1, Chapter 8, fig:pul-slater-steps. The rules of Slater for an outer electron of chlorine, as a staircase of bars."""

from _p1_08 import CLOUD, LEFT, PULL, PUSH, slater, tint

from chb.figlib import FULL, figure

STEPS = [("17 protons pull", 17.0, PULL), ("6 electrons in the same shell", 6 * 0.35, PUSH),
         ("8 electrons one shell deeper", 8 * 0.85, PUSH), ("2 electrons in 1s", 2 * 1.0, PUSH)]
KEPT = STEPS[0][1] - sum(v for _, v, _ in STEPS[1:])
assert f"{KEPT:.2f}" == f"{slater(17)[2]:.2f}" == "6.10"


@figure("p1-08-slater-steps", size=(FULL, 2.35), kind="graph",
        alt="Five bars below each other on one scale from 0 to 17. The first is the pull of 17 protons. The next three take "
            "parts away: 6 times 0.35 is 2.10, 8 times 0.85 is 6.80, 2 times 1.00 is 2.00. The last bar is the rest, 6.10.")
def slater_steps(c):
    k, h, right = 0.42, 0.62, 17.0
    c.path([(17 * k, 0.55), (17 * k, -4.9)], color=tint(CLOUD, 0.3), width=0.5, dash="dashed")
    for i, (word, v, colour) in enumerate((*STEPS, ("what is left", KEPT, LEFT))):
        y = -1.08 * i
        a, b = (0.0, v) if i in (0, 4) else (right - v, right)
        c.polygon([(a * k, y - h / 2), (b * k, y - h / 2), (b * k, y + h / 2), (a * k, y + h / 2)],
                  fill=tint(colour, 0.0 if i in (0, 4) else 0.45), color=colour, width=0.8)
        if i:
            c.path([(right * k if i < 4 else b * k, y + h / 2), (right * k if i < 4 else b * k, y + 1.08 - h / 2)], color="muted", width=0.5)
        right = b if i == 0 else a if i < 4 else right
        c.text((17 * k + 1.5, y), word, pos="right")
        c.text((17 * k + 1.3, y), f"{'-' if 0 < i < 4 else ''}{v:.2f}".replace("-", "\u2212") if i else "17", pos="left", color=colour)
