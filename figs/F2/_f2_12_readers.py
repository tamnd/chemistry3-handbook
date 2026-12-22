"""F2, Chapter 12: twelve details of the page on sand and salt, and five readers. A model of this book, not a measurement.

The details stand in the order in which people often write them. Each reader brings some of them along, and needs the page for the rest.
"""

DETAILS = ["what was in it", "how much of each", "how much water", "which filter", "two rinses, 15 mL", "water at 40 °C", "stirred until no grain was left", "sand onto the paper last",
           "dried in the open air", "weighed on two days", "how the paper is folded", "the tube hangs free"]
READERS = [("you, tomorrow", {1, 2, 3}), ("your partner", {2, 3, 5}), ("you, in a year", {1, 2, 3, 5, 6, 8}), ("a chemist abroad", {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}), ("a beginner", set(range(1, 13)))]


def can(reader, n):
    """True when the first n details give this reader everything that is missing."""
    return READERS[reader][1] <= set(range(1, n + 1))


COUNT = [sum(can(r, n) for r in range(5)) for n in range(13)]
assert COUNT == [0, 0, 0, 1, 1, 2, 2, 2, 3, 3, 4, 4, 5]
