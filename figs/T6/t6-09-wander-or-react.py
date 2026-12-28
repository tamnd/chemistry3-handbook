"""T6, Chapter 9, section 3. Ten walkers in a pore: how deep each one gets, and how it ends."""

# names
import math

from _t6 import A, BACK, mol, page, rect, says, tint, words
from _t6_09 import CLAY, modulus

from chb.figlib import FULL, figure
# end

H = 2.9
CELLS, CHANCE = 20, 1 / 32                                          # 20 cells, and the modulus is 5


def walk(seed):
    """The places of a walker that starts in the second cell, and True if it reacts in the end."""
    s, x, road = seed, 2, [2]
    for _ in range(400):
        s = s * 48271 % 2147483647
        if s / 2147483647 < CHANCE:
            return road, True
        s = s * 48271 % 2147483647
        x = min(CELLS, x + (1 if s % 2 == 0 else -1))
        road.append(x)
        if x == 0:
            return road, False
    raise ValueError("too long")


@figure("t6-09-wander-or-react", size=(FULL, H), kind="particles",
        alt="A pore, drawn as ten lanes, one for each of ten walkers. The open end is at the left and the closed end at the right. Each lane has a zigzag line for the way of one walker. Some come out again at the left, the others turn to a ringed B at some place, and no walker comes near the closed end.")
def way(c):
    page(c, FULL, H)
    assert abs(CELLS * math.sqrt(2 * CHANCE) - 5) < 1e-9
    x0, x1, top, step = 2.3, 12.9, 6.55, 0.5
    ends = []
    for k in range(10):
        road, done = walk(9001 + 1009 * k)
        ends.append((max(road), done))
        y = top - step * k
        rect(c, x0, y - 0.17, x1, y + 0.17, colour=None, width=0, fill="#ffffff" if k % 2 else tint(CLAY, 0.93), layer=BACK)
        at = [(x0 + (x1 - x0) * v / CELLS, y + 0.17 - 0.34 * i / max(1, len(road) - 1)) for i, v in enumerate(road)]
        c.path(at, color=A, width=0.9)
        if done:
            mol(c, *at[-1], "B", 0.11)
        else:
            c.arrow((x0, at[-1][1]), (x0 - 0.55, at[-1][1]), color=A, width=1.2)
    for y in (top + 0.28, top - 9.28 * step - 0.14):
        c.segment((x0, y), (x1, y), color=CLAY, width=2.4)
    c.segment((x1, top + 0.28), (x1, top - 9.28 * step - 0.14), color=CLAY, width=4.0)
    words(c, 0.95, 4.3, ["open", "end"])
    words(c, x0, 1.25, "outside", colour="mutedtext", pos="right", gap=0)
    words(c, x1, 1.25, "middle of the slab", colour="mutedtext", pos="left", gap=0)
    n = sum(d for _, d in ends)
    words(c, 0.4, 0.5, f"{n} of 10 reacted, {10 - n} came out again", pos="right", gap=0)
    says(c, 13.35, 0.5, "simulated with a fixed start")
