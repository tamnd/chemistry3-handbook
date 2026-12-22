"""The made-up reaction of F2, Chapter 9: in each half hour six tenths of what is left of the starting substance reacts.

Three figures draw it. The shares are computed. How dark a spot is drawn follows from its share, and below 5 percent nothing is drawn.
"""

LEFT = 0.4                       # of the starting substance after each half hour
TIMES = (0, 30, 60, 90, 120)     # in minutes
SEEN = 0.05                      # what an eye still sees on a plate with 10 micrograms, a value for the sum
HIGH, LOW = 36, 17               # the ways of the two spots, in mm


def share(minutes):
    """The share of the starting substance that is left."""
    return LEFT ** (minutes / 30)


def dark(x):
    """How dark the spot of a share x is drawn, from 0 to 1."""
    return 0.0 if x < SEEN else min(1.0, 0.16 + 0.84 * x ** 0.6)


assert [round(100 * share(t), 1) for t in TIMES] == [100, 40, 16, 6.4, 2.6]
assert dark(share(90)) > 0 == dark(share(120))
