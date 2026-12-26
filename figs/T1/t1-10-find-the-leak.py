"""T1, Chapter 10, Section 5. The water meter of a house in a night, with a leak and without one."""

from _t1_10 import FULL, GREY, IN, OUT, dot, figure, page, plot, poly, words

H = 3.0
TIGHT = [(0, 0), (0.6, 0), (0.7, 45), (1.5, 45), (1.55, 51), (6, 51), (6.4, 57), (6.6, 95), (7.2, 95), (7.3, 125), (8, 130)]
LEAKY = [(t, v + 6 * t) for t, v in TIGHT]
assert abs((51 + 6 * 6) - (51 + 6 * 2) - 24) < 1e-9


@figure("t1-10-find-the-leak", size=(FULL, H), kind="graph",
        alt="What a water meter has counted since 23 o'clock, in litres, against the time to 7 o'clock. In both houses the line jumps when somebody uses water late in the evening and early in the morning. Between one and five o'clock the line of the tight house is flat. The line of the other house climbs by 24 litres in these four hours.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.1, 10.4, 6.3), (0, 8.2), (0, 185), range(9), (0, 50, 100, 150), "Time of day", "Counted since 23:00, L", tick=lambda t: f"{(23 + t) % 24}:00")
    for u in (2, 6):
        c.segment(at(u, 0), at(u, 150), color="muted", width=0.7, dash="dashed")
    words(c, at(4, 0)[0], at(0, 140)[1], "everybody is asleep", colour=GREY)
    poly(c, at, TIGHT, IN)
    poly(c, at, LEAKY, OUT, dash="dashed")
    for u in (2, 6):
        dot(c, at(u, 51 + 6 * u), OUT)
    words(c, at(3.7, 0)[0], at(0, 93)[1], "24 L more", colour=OUT)
    words(c, at(4.1, 0)[0], at(0, 35)[1], "flat: nothing runs", colour=IN)
    words(c, 10.7, at(0, 178)[1], "with a leak", pos="right", colour=OUT)
    words(c, 10.7, at(0, 130)[1], "tight house", pos="right", colour=IN)
