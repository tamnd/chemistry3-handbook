"""M2, Chapter 7, fig:rtb-s-and-p. A band of s orbitals runs up with k, and a band of p orbitals that point along the chain runs down."""

from _m2_bands import (
    BAND,
    FULL,
    SECOND,
    beads,
    dumbbell,
    figure,
    k_frame,
    math,
    np,
    page,
    say,
)


@figure("m2-07-s-up-p-down", size=(FULL, 3.0), kind="graph",
        alt="In the middle a frame with two curves over k. The lower one, made of s orbitals, runs up from k equal to 0 to pi over a. The upper one, made of p orbitals, runs "
            "down. Left, the orbitals at k equal to 0: the s orbitals all have a plus, and between two p orbitals a plus meets a minus. Right, the orbitals at pi over a: "
            "the signs of the s orbitals change, and between two p orbitals like signs meet.")
def two(c):
    page(c, FULL, 3.0)
    f = k_frame(c, (4.75, 1.2, 8.35, 6.7), up=(-3, 5.4), ticks=False)
    for t, name in ((0, "0"), (math.pi, r"\pi/a")):
        c.label((f(t, 0)[0], 1.2), name, pos="below", gap=4)
    s, p = [f(t, -0.9 - 1.3 * math.cos(t)) for t in np.linspace(0, math.pi, 80)], [f(t, 3.4 + 1.2 * math.cos(t)) for t in np.linspace(0, math.pi, 80)]
    c.path(s, color=BAND, width=2.2)
    c.path(p, color=SECOND, width=2.2)
    c.text((6.6, 2.5), "s", pos="right", color=BAND, gap=5)
    c.text((6.6, 5.4), "p", pos="right", color=SECOND, gap=5)
    for x0, sign in ((0.75, 1), (10.0, -1)):
        q, r = (s[0], p[0]) if sign == 1 else (s[-1], p[-1])
        beads(c, x0, q[1], [1, sign, 1, sign], step=0.86, r=0.36)
        for j in range(4):
            dumbbell(c, x0 + 0.86 * j, r[1], sign**j, h=0.41, w=0.24)
        say(c, x0 + 1.29, q[1] - 0.72, "like signs meet" if sign == 1 else "unlike signs meet", color="mutedtext")
        say(c, x0 + 1.29, r[1] + (-0.6 if sign == 1 else 0.6), "unlike signs meet" if sign == 1 else "like signs meet", color="mutedtext")
    c.label((4.75, 6.95), "E", pos="left", gap=4)
