"""A2, Chapter 8, fig:cpl-tree. A tree with the steps 17.4 and 10.8 Hz, and the signal at its feet."""

from _a2_08 import BIG, FULL, GREY, SMALL, STRUT, branches, drawn, figure, page, span

HZ, MID = 0.25, 6.0


@figure("a2-08-tree-two-kinds", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="A tree that grows downwards. One line splits into two that are 17.4 Hz apart, and each of these splits into two that are 10.8 Hz apart. Below the four "
            "ends stands a computed signal with four lines of the same height.")
def tree(c):
    page(c, FULL, 3.5)
    steps = (17.4, 10.8)
    _, y = branches(c, MID, 8.6, 1.3, steps, HZ)
    for text, at in (("no neighbour asked", 8.45), ("one asked", 6.85), ("both asked", 5.2)):
        c.text((10.2, at), STRUT + text, color=GREY, pos="right", gap=0)
    span(c, MID - 8.7 * HZ, MID + 8.7 * HZ, 6.95, "17.4 Hz", BIG, gap=1)
    for s in (-1, 1):
        span(c, MID + (s * 8.7 - 5.4) * HZ, MID + (s * 8.7 + 5.4) * HZ, 5.35, "10.8 Hz", SMALL, gap=1)
    lines = [(a * 8.7 + b * 5.4, 0.25) for a in (-1, 1) for b in (-1, 1)]
    for at, _ in lines:
        c.segment((MID + at * HZ, y - 0.1), (MID + at * HZ, 3.75), color=GREY, width=0.7, dash="dotted")
    c.segment((1.4, 0.95), (10.6, 0.95), color="ink", width=0.7)
    drawn(c, lambda f: MID + f * HZ, 0.95, 2.6, lines, -18.3, 18.3, 0.9)
    c.text((MID, 0.45), STRUT + "four lines, equally high: dd")
