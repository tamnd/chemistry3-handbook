"""P1, Chapter 14, fig:sti-problem-unknown-solids. Four solids without names: melting point, and two lamps for each."""

from _p1_14 import HOT, PULL

from chb.figlib import FULL, figure, tint

FOUR = (("A", 230, True, True), ("B", 750, False, True), ("C", 150, False, False), ("D", 2000, False, False))
LONG = 6.6                                               # cm for 2200 degrees


def lamp(c, x, y, on):
    c.circle((x, y), 0.2, fill=tint(HOT, 0.35) if on else "white", width=1.0)
    c.segment((x - 0.14, y - 0.14), (x + 0.14, y + 0.14), width=0.8)
    c.segment((x - 0.14, y + 0.14), (x + 0.14, y - 0.14), width=0.8)
    if on:
        for u, v in ((1, 0), (0.7, 0.7), (0, 1), (-0.7, 0.7), (-1, 0), (-0.7, -0.7), (0, -1), (0.7, -0.7)):
            c.segment((x + 0.27 * u, y + 0.27 * v), (x + 0.4 * u, y + 0.4 * v), color=HOT, width=1.2)


@figure("p1-14-problem-unknown-solids", size=(FULL, 2.1), kind="graph",
        alt="Four rows. A melts at 230 degrees Celsius, and both the solid and the melt light the lamp. B melts at 750, only "
            "its melt lights the lamp. C melts at 150 and D at 2000, and with both the lamp stays dark, solid and molten.")
def unknown_solids(c):
    c.fixed = 1.0
    top = 4.0
    for x, words in ((0.9, "melting point in °C"),):
        c.text((x, top + 0.45), words, pos="right", size="footnotesize")
    c.text((9.4, top + 0.45), "solid", pos="center", size="footnotesize")
    c.text((11.4, top + 0.45), "melt", pos="center", size="footnotesize")
    for t in (0, 500, 1000, 1500, 2000):
        x = 1.0 + LONG * t / 2200
        c.segment((x, 0.1), (x, top), color="muted", width=0.5)
        c.text((x, -0.18), str(t), pos="center", size="footnotesize")
    for k, (name, melts, solid, melt) in enumerate(FOUR):
        y = top - 0.5 - 0.98 * k
        c.text((0.5, y), name, pos="center")
        c.polygon([(1.0, y - 0.24), (1.0 + LONG * melts / 2200, y - 0.24), (1.0 + LONG * melts / 2200, y + 0.24), (1.0, y + 0.24)],
                  fill=tint(PULL, 0.45), width=0.8)
        c.text((1.1 + LONG * melts / 2200, y), str(melts), pos="right", size="footnotesize", halo=True)
        lamp(c, 9.4, y, solid)
        lamp(c, 11.4, y, melt)
    c.view(0, 12.9, -0.45, top + 0.75)
