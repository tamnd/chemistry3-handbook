"""F3, Chapter 10, fig:odd-lab-three-pulls. How hard one result pulls at the middle, by its distance, for three rules."""

from _f3_10 import FAR, MID, READ

from chb.figlib import FULL, figure


@figure("f3-10-lab-three-pulls", size=(FULL, 1.9), kind="graph",
        alt="Three small graphs of the pull of a result against its distance from the middle, from minus 4 to 4 widths. Mean: a straight line that "
            "never ends. Median: a step from minus one to one. Limited vote: a straight line that becomes level at 1.5 widths on each side.")
def three_pulls(c):
    for k, (words, colour) in enumerate((("mean", FAR), ("median", READ), ("limited vote", MID))):
        x0, w = 5.2 * k, 0.5
        c.segment((x0 - 4.2 * w, 0), (x0 + 4.2 * w, 0), width=0.6)
        c.segment((x0, -1.5), (x0, 1.5), width=0.6)
        for t in (-4, -2, 2, 4):
            c.tick((x0 + t * w, 0))
            c.label((x0 + t * w, 0), f"{t}", pos="below", size="footnotesize", tick=True)
        path = {0: [(-4, -1.45), (4, 1.45)], 1: [(-4, -0.65), (0, -0.65), (0, 0.65), (4, 0.65)],
                2: [(-4, -0.544), (-1.5, -0.544), (1.5, 0.544), (4, 0.544)]}[k]
        for a, b in zip(path, path[1:], strict=False):
            c.segment((x0 + a[0] * w, a[1]), (x0 + b[0] * w, b[1]), color=colour, width=2.0)
        c.text((x0, 1.85), words, pos="center", color=colour, gap=0)
    c.text((5.2, -1.85), "distance from the middle, in widths", pos="center", gap=0)
