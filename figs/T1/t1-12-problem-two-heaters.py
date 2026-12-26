"""T1, Chapter 12, exercises. What two heaters have cost in all since they were bought, without interest."""

from _t1 import page
from _t1_12 import GAS, PLANT, plot, thousands, words

from chb.figlib import FULL, figure

H = 3.1
HEATERS = [("first", 400, 600, GAS), ("second", 2500, 250, PLANT)]


@figure("t1-12-problem-two-heaters", size=(FULL, H), kind="graph",
        alt="Two straight lines. Across go the years from 0 to 10, up go euros from 0 to 7000. The first heater begins at 400 euros and rises to 6400 after ten years. The second one begins at 2500 euros and rises to 5000. The lines cross after 6 years at 4000 euros.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.2, 11.6, 6.5), (0, 10), (0, 7000), range(11), range(0, 7001, 1000), xlabel="years", ylabel="euros in all", grid=True, ytick=thousands)
    for name, start, each, colour in HEATERS:
        end = start + 10 * each
        c.segment(at(0, start), at(10, end), color=colour, width=2.0)
        words(c, 11.7, at(0, end)[1], name, pos="right", gap=2, colour=colour)
