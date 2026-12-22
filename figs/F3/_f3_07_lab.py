"""Shared by the figures of the home lab of F3, Chapter 7: the simulated tea bags, and the numbers that the text prints."""

import math

from _f3_07 import T95, deviation, mean

# Twenty bags on a scale with a step of 0.01 g, then all of them at once, then five empty ones. Simulated: the tea of a bag follows
# a bell around 2.05 g with 0.07 g, its paper one around 0.31 g with 0.01 g (made up), and the scale scatters by 0.004 g.
BAGS = [2.41, 2.34, 2.28, 2.29, 2.36, 2.33, 2.28, 2.46, 2.38, 2.34, 2.40, 2.44, 2.38, 2.56, 2.40, 2.26, 2.23, 2.31, 2.43, 2.39]
ALL, FIVE = 47.26, 1.54

M10, S10 = mean(BAGS[:10]), deviation(BAGS[:10])
NEXT10 = T95[9] * S10 * math.sqrt(1 + 1 / 10)      # half the range for one more bag, from ten
M20, S20 = mean(BAGS), deviation(BAGS)
U20 = S20 / math.sqrt(20)
MEAN20 = T95[19] * U20                              # half the range for the mean
NEXT20 = T95[19] * S20 * math.sqrt(1 + 1 / 20)      # half the range for one more bag, from twenty

assert (f"{M10:.3f}", f"{S10:.3f}", f"{M10 - NEXT10:.2f}", f"{M10 + NEXT10:.2f}") == ("2.347", "0.058", "2.21", "2.49")
assert sum(abs(x - M10) <= NEXT10 for x in BAGS[10:]) == 9
assert abs(M20 - 2.3635) < 1e-9 and (f"{S20:.3f}", f"{U20:.3f}") == ("0.079", "0.018")
assert (f"{M20 - MEAN20:.2f}", f"{M20 + MEAN20:.2f}", f"{M20 - NEXT20:.2f}", f"{M20 + NEXT20:.2f}") == ("2.33", "2.40", "2.20", "2.53")
assert abs(sum(BAGS) - 47.27) < 1e-9 and f"{ALL - 4 * FIVE:.1f}" == "41.1"

__all__ = ["ALL", "BAGS", "FIVE", "M10", "M20", "MEAN20", "NEXT10", "NEXT20"]
