"""T4, Chapter 4, Section 5. Argon in the loop, round after round."""

from _t4_04 import FULL, GONE, RIGHT, WRONG, argon, figure, page, plot, poly, words

H = 2.7


@figure("t4-04-argon-builds-up", size=(FULL, H), kind="graph",
        alt="A graph of the argon before the converter in percent against the number of rounds from 0 to 100. Without a purge the line climbs from 1 percent to 13 and goes on. With a purge of 2 percent it bends and stays below 8. With 5 percent it stays below 4.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.2, 1.2, 10.6, 5.6), (0, 100), (0, 15), (0, 20, 40, 60, 80, 100), (0, 5, 10, 15), "rounds of the gas", "argon in the loop, percent", grid=True)
    for purge, ink, name in ((0, WRONG, "no purge"), (0.02, GONE, "2 percent purged"), (0.05, RIGHT, "5 percent purged")):
        line = argon(purge, 100)
        poly(c, at, list(enumerate(line)), ink, width=2.0)
        words(c, 10.75, at(0, line[-1])[1], name, pos="right", colour=ink)
    words(c, 13.3, 6.2, "computed, 1 percent in the fresh gas", pos="left", colour="mutedtext")
