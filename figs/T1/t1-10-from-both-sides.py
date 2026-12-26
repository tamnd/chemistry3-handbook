"""T1, Chapter 10, Section 3. Two buckets, one empty and one full, under equal taps. Both go to the same level."""

from _t1_10 import FULL, GREY, WATER, figure, math, page, plot, poly, tint, words

H = 3.1
K = 2.5 / math.sqrt(5)
AREA = 150                                    # cm2, our narrow bucket


def way_of(h):
    """The level every minute for an hour, in cm: 3.75 mL/s in and k times the root of the level out."""
    out, dt = [(0, h)], 0.1
    for k in range(1, 36001):
        h += dt * (3.75 - K * math.sqrt(h)) / AREA
        if k % 600 == 0:
            out.append((k * dt / 60, h))
    return out


LOW, HIGH = way_of(0.0), way_of(20.0)
assert all(abs(rows[t][1] - v) < 0.06 for rows, says in ((LOW, (6.5, 8.95, 11.1)), (HIGH, (16.1, 13.86, 11.44))) for t, v in zip((10, 20, 60), says))


@figure("t1-10-from-both-sides", size=(FULL, H), kind="graph",
        alt="The level in centimetres against the time from 0 to 60 minutes for two buckets. One starts empty: 6.5 centimetres after 10 minutes, 9 after 20 and 11.1 after 60. The other starts at 20 centimetres: 16.1 after 10 minutes, 13.9 after 20 and 11.4 after 60. Both bend toward a dashed line at 11.25 centimetres.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.1, 10.4, 6.7), (0, 62), (0, 21), range(0, 61, 10), (0, 5, 10, 15, 20), "Time, min", "Level, cm", grid=True)
    c.segment(at(0, 11.25), at(62, 11.25), color=GREY, width=1.1, dash="dashed")
    poly(c, at, LOW, WATER)
    poly(c, at, HIGH, tint(WATER, 0.45))
    words(c, at(9, 0)[0], at(0, 3.5)[1], "starts empty", pos="right", colour=WATER)
    words(c, at(9, 0)[0], at(0, 18.6)[1], "starts at 20 cm", pos="right", colour=WATER)
    words(c, 10.75, at(0, 11.25)[1], "11.25 cm", pos="right", colour=GREY)
