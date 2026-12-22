"""F2, Chapter 3, fig:eha-arm-and-eddy. A slow and a fast arm at the opening of a hood."""

from _f2_03 import LIQUID, air, flask, hood, person, vapour

from chb.figlib import FULL, figure


@figure("f2-03-arm-and-eddy", size=(FULL, 2.7), kind="drawing",
        alt="Two hoods from the side with a person in front. In (a) the arm comes out slowly; the arrows of the air go into the hood above and below the arm, and the dots of "
            "vapour stay inside. In (b) the arm comes out fast; behind the hand the arrows curl, and dots of vapour are in the opening and in front of the chest.")
def arm(c):
    c.view(0, 13.4, 0, 6.8)
    s = 0.92
    for i, fast in enumerate((False, True)):
        at = (3.1 + 6.6 * i, 1.1)
        hood(c, at, s, sash=1.7, duct=0.5)
        air(c, at, s, [(-1.9, 0.45), (-0.8, 0.38), (0.5 if fast else 1.45, 0.33)])
        if not fast:
            air(c, at, s, [(-1.9, 0.8), (-0.8, 0.7), (1.4, 0.55)])
        air(c, at, s, [(1.9, 0.25), (2.5, 0.18), (2.9, 0.5), (2.92, 2.4), (2.75, 4.2), (2.6, 4.9)])
        flask(c, (at[0] + 1.75 * s, at[1]))
        dots = [(0, 0.1), (0.14, 0.25), (0.35, 0.35), (0.3, 0.62), (0.5, 0.8), (0.42, 1.1)]
        vapour(c, (at[0] + 1.75 * s, at[1] + 0.78), dots)
        p = (at[0] - 1.25 * s, at[1] + 1.95 * s)
        person(c, p, s, reach=(1.72, -1.02))
        if fast:
            air(c, at, s, [(1.35, 1.2), (1.05, 1.3), (0.8, 1.15), (0.85, 0.9), (1.15, 0.92)], colour=LIQUID, width=1.1)
            air(c, at, s, [(1.15, 0.5), (0.7, 0.42), (0.2, 0.62), (-0.35, 0.5), (-0.6, 0.72), (-0.45, 0.95)], colour=LIQUID, width=1.1)
            vapour(c, at, [(1.05, 1.08), (1.3, 1.0), (0.25, 0.75), (-0.05, 0.5), (-0.4, 0.68), (-0.55, 0.42)])
        length = 1.5 if fast else 0.6
        c.segment((at[0] + 1.75 * s, at[1] + 1.52 * s), (at[0] + (1.75 - length) * s, at[1] + 1.52 * s), color=LIQUID if fast else "ink", width=1.7, arrow="->")
        c.text((at[0] - 2.75, 6.2), "(a)" if not fast else "(b)", gap=0)
        c.text((at[0] - 2.5, 6.2), "slow" if not fast else "fast", pos="right", gap=3)
