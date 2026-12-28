"""B2, Chapter 11, fig:mtc-ratchet. A model of a ring that shakes, with and without H+."""

from _b2_11 import GREY, TURN, Plot, np, page, say
from chb.figlib import FULL, figure

H = 2.8


@figure("b2-11-ratchet-of-steps", size=(FULL, H), kind="graph",
        alt="Two zigzag lines on a graph with 600 random steps to the right and passed teeth upwards. The grey line wanders up and down near zero. "
            "The green line shakes as much, but it never goes back over a tooth that it has passed, and so it climbs like a staircase.")
def draw(c):
    page(c, FULL, H)
    rng = np.random.default_rng(11)
    kicks = rng.choice((-1, 1), size=(2, 600))
    free, caught, floor = [0], [0], 0
    for a, b in kicks.T:
        free.append(free[-1] + int(a))
        caught.append(max(floor, caught[-1] + int(b)))
        floor = max(floor, caught[-1] // 6 * 6)
    low, high = -6, 18
    assert min(free) > 6 * low and max(max(free), max(caught)) < 6 * high
    p = Plot(c, (1.5, 1.4, 11.2, 6.3), (0, 600), (low, high))
    p.axes(range(0, 601, 100), range(low, high + 1, 6), "random steps, each a sixth of a tooth", "teeth passed", grid=True)
    p.level(0, dash="solid", width=0.7)
    p.points(range(601), [v / 6 for v in free], GREY, 1.1)
    p.points(range(601), [v / 6 for v in caught], TURN, 1.6)
    say(c, 11.35, p.v(caught[-1] / 6) + 0.2, "with H⁺:", "right", TURN)
    say(c, 11.35, p.v(caught[-1] / 6) - 0.25, "no way back", "right", TURN)
    say(c, 11.35, p.v(free[-1] / 6) + 0.2, "without H⁺:", "right", GREY)
    say(c, 11.35, p.v(free[-1] / 6) - 0.25, "to and fro", "right", GREY)
