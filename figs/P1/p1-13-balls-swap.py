"""P1, Chapter 13, fig:gas-balls-swap. Two equal balls meet head on: they swap their velocities, and the wall sees no difference."""

from _p1_13 import AIR, OXYGEN, tint

from chb.figlib import FULL, figure

L = 6.0                                  # the wall
FAST, SLOW, MEET, AT = 2.0, -1.0, 1.5, 3.0          # the two velocities, the time and the place of the meeting
END = MEET + (L - AT) / FAST             # the time of the hit on the wall
assert END == 3.0
R = 0.2


@figure("p1-13-balls-swap", size=(FULL, 2.7), panels=2, kind="drawing",
        alt="Two pictures with time running down and a wall on the right. Left, a blue ball comes fast from the left and a "
            "red one slowly from the right. They meet, the blue one goes back slowly, and the red one goes on fast to the "
            "wall. Right, the two balls fly through each other, and the blue one hits the wall at the same moment and as fast.")
def balls_swap(*panels):
    for i, (c, words) in enumerate(zip(panels, ("they meet and swap", "as if they flew through"), strict=True)):
        c.view(-0.9, 6.7, -4.0, 0.75)
        c.caption = words
        c.polygon([(L + R, -3.75), (L + R + 0.3, -3.75), (L + R + 0.3, 0.45), (L + R, 0.45)], fill="light", width=0.7)
        first, second = (AIR, OXYGEN) if i else (OXYGEN, AIR)              # who is fast and who is slow after the meeting
        ways = ((AT - FAST * MEET, FAST, AIR, 0, MEET), (AT - SLOW * MEET, SLOW, OXYGEN, 0, MEET),
                (AT, FAST, first, MEET, END), (AT, SLOW, second, MEET, END + 0.35))
        for x, v, colour, t0, t1 in ways:
            a, b = (x, -1.15 * t0), (x + v * (t1 - t0), -1.15 * t1)
            c.path([a, b], color=colour, width=0.9, dash="dashed")
            for k in range(4 if t0 == 0 else 5):
                t = t0 + 0.5 * k + (0.25 if t0 else 0)
                if t <= t1 and not (t == t1 and t0 == 0):
                    c.circle((x + v * (t - t0), -1.15 * t), R, fill=tint(colour, 0.35), color=colour, width=0.8)
        c.circle((L, -1.15 * END), R, fill=tint(first, 0.35), color=first, width=0.8)
        c.arrow((0.05, 0.45), (1.25, 0.45), color=AIR, width=1.5)
        c.arrow((4.6, 0.45), (4.0, 0.45), color=OXYGEN, width=1.5)
        c.arrow((-0.6, 0.0), (-0.6, -3.6), color="muted", width=0.8)
        c.text((-0.6, -3.62), "time", color="muted", pos="below", gap=1)
