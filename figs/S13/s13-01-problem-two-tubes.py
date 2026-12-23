"""S13, Chapter 1, fig:ray-problem-two-tubes. Two tubes with a shifted spot; the reader finds the sign of the plates."""

from _s13_01 import (
    ELECTRON,
    GLOW,
    WIDE,
    anode,
    bend,
    cathode,
    figure,
    page,
    plate,
    tube,
)


@figure("s13-01-problem-two-tubes", size=(WIDE, 2.75), kind="apparatus",
        alt="Two equal tubes, A above and B below. In each a ray runs from the minus plate through a hole and then between two plates with "
            "question marks. In tube A the spot is one step below the middle, in tube B two steps above it.")
def tubes(c):
    page(c, WIDE, 2.75)
    for name, y, step in (("A", 5.2, -1), ("B", 1.75, 2)):
        end = tube(c, 1.2, y, long=8.4, neck=0.62, belly=1.4)
        cathode(c, 1.85, y)
        anode(c, 2.9, y, h=0.8, neck=0.62)
        for s in (1, -1):
            plate(c, 4.0, 5.9, y + (0.3 if s > 0 else -0.42), 0.12)
            c.text((4.95, y + 0.62 * s), "?", pos="above" if s > 0 else "below", gap=2)
        hit = end - 0.16 - 0.06 * abs(step)
        slope = 0.4 * step / (hit - 4.95)
        path = bend(4.0, 5.9, y, slope, hit)
        c.path([(1.96, y), *path], color=ELECTRON, width=1.4)
        c.circle(path[-1], 0.1, color=GLOW, fill=GLOW, width=0.4)
        for k in range(-2, 3):
            c.segment((end + 0.15, y + 0.4 * k), (end + (0.4 if k else 0.55), y + 0.4 * k), color="muted", width=0.7)
        c.text((0.35, y), name, pos="center")
