"""O3, Chapter 3: ethane shares by angle."""

from _o3_03 import BARRIER, dots, height
from _o3_03_draw import FULL, page, axes, EMPTY_INK, FULL_INK, np, words, figure


@figure("o3-03-ethane-shares-by-angle", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="One thousand dots over an axis of the angle from 0 to 360 degrees. They stand in three piles at 60, 180 and 300 "
            "degrees. Near the tops at 0, 120, 240 and 360 degrees there are almost none. Over the dots runs the curve of the "
            "energy with its three hills.")
def ethane_shares_by_angle(c):
    page(c, FULL, 2.6)
    turns = dots(BARRIER, 1000, 7)
    at = axes(c, (0.9, 13.0, 1.15, 5.9), (0, 360), (0, 54), [0, 60, 120, 180, 240, 300, 360], [], "angle between the two halves, degrees", "")
    wide = 4.0
    for k in range(int(360 / wide)):
        n = int(((turns >= k * wide) & (turns < (k + 1) * wide)).sum())
        for i in range(n):
            x, y = at((k + 0.5) * wide, 0.7 + 1.0 * i)
            c.circle((x, y), 0.05, n=10, fill=FULL_INK, color=None)
    t = np.linspace(0, 360, 181)
    c.path([at(u, 2 + 48 * v / BARRIER) for u, v in zip(t, height(t))], color=EMPTY_INK, width=1.0, dash="dashed")
    words(c, 1.05, 6.2, "each dot: one molecule of 1000", FULL_INK, pos="right")
    words(c, 12.95, 6.2, "dashed: the energy, 12.5 kJ/mol on top", EMPTY_INK, pos="left")
