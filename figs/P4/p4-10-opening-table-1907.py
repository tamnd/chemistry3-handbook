"""P4, Chapter 10, fig:whl-opening. The five runs of 1907: the product that was put in, and what the reaction made."""

from _p4_10 import FIRST, FORMED, FULL, HIDDEN, page, tint

from chb.figlib import figure

RUNS = list(zip(FIRST["HBr"], FIRST["x"], strict=True))
assert [x for _, x in RUNS] == [0.1194, 0.1191, 0.1068, 0.0916, 0.0806]


@figure("p4-10-opening-table-1907", size=(FULL, 2.85), kind="graph",
        alt="Five runs, each with two bars. The upper bar is the hydrogen bromide put in at the start: 0, 0, 0.920, 1.250 and 1.692. The "
            "lower bar is what formed in 25 minutes: 0.1194, 0.1191, 0.1068, 0.0916 and 0.0806. The more was put in, the less was made.")
def opening(c):
    page(c, FULL, 2.85)
    x0 = 1.7
    for i, (put, made) in enumerate(RUNS):
        y = 5.75 - 1.2 * i
        c.text((0.1, y - 0.02), f"run {i + 1}", pos="right", gap=0)
        for v, k, dy, colour, text in ((put, 5.2, 0.22, HIDDEN, f"{put:.3f}" if put else "none"), (made, 74, -0.22, FORMED, f"{made:.4f}")):
            if v:
                c.polygon([(x0, y + dy - 0.17), (x0 + k * v, y + dy - 0.17), (x0 + k * v, y + dy + 0.17), (x0, y + dy + 0.17)],
                          fill=tint(colour, 0.35), color=colour, width=0.6)
            c.text((x0 + k * v, y + dy), text, pos="right", gap=4, color=colour, tick=True)
    c.segment((x0, 6.35), (x0, 0.45), width=0.8)
    c.text((x0, 6.8), "put in at the start", pos="right", gap=0, color=HIDDEN)
    c.text((x0 + 4.2, 6.8), "made in 25 minutes, on a longer scale", pos="right", gap=0, color=FORMED)
