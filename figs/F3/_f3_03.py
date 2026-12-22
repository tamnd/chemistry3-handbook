"""Shared by the figures of F3, Chapter 3: the colours of the chapter, the 100 analyses of the rod, and drawing helpers.

The results are those of data/F3/youden-sp672 (Youden 1984, Table 6): the magnesium at 50 spots of a rod, each analysed
two times. All masses of magnesium are counted here in thousandths of one percent, so 0.068 percent is 68. RESULTS has
them in the order of the table, spot after spot, with the first and then the second result of each spot. Each number
that the text gives for them is checked here with an `assert`.
"""

import math
import os
from collections import Counter

from chb.figlib import physics as ph
from chb.figlib import tint

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")

# The colours of the chapter. All have 4:1 or more on white.
READ = "#4C7391"         # a reading, and a bar that counts readings, grey-blue
MEAN = "#B3471B"         # the mean, red-brown
SPREAD = "#5B3E8C"       # the standard deviation, violet

_rod = ph.read_table(os.path.join(ROOT, "data", "F3", "youden-sp672", "extract", "rod.csv"))
SPOTS = [(int(b), int(p), round(1000 * a), round(1000 * z)) for b, p, a, z in
         zip(_rod["bar"], _rod["position"], _rod["first_percent"], _rod["second_percent"], strict=True)]
RESULTS = [v for spot in SPOTS for v in spot[2:]]
COUNTS = Counter(RESULTS)


def mean(v):
    return sum(v) / len(v)


def deviation(v):
    """The standard deviation, with N - 1."""
    m = mean(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))


M, S = mean(RESULTS), deviation(RESULTS)          # in thousandths of one percent
assert len(RESULTS) == 100 and abs(M - 67.76) < 1e-9 and abs(S - 3.036) < 0.0005
assert [COUNTS[k] for k in range(62, 77)] == [1, 5, 6, 9, 13, 15, 15, 15, 7, 6, 2, 3, 0, 1, 1] and COUNTS[82] == 1
assert sum(abs(v - M) <= S for v in RESULTS) == 74 and sum(abs(v - M) <= 2 * S for v in RESULTS) == 97
# The first five results of bar 5, the example that is computed by hand.
FIVE = [a for b, p, a, z in SPOTS if b == 5 and p <= 5]
assert FIVE == [69, 71, 68, 71, 66] and mean(FIVE) == 69 and abs(deviation(FIVE) - 2.12) < 0.005


def percent(k):
    """The label of k thousandths of one percent."""
    return f"{k / 1000:.3f}"


def bars(f, counts, width=1.0, colour=READ, k=0.6, first=None):
    """Bars in the frame f. counts maps the left edge of a bin (or, with first=None, its middle) to a number."""
    for x, n in counts.items():
        if n == 0:
            continue
        a = x - width / 2 if first is None else x
        f.c.polygon([f(a, 0), f(a + width, 0), f(a + width, n), f(a, n)], fill=tint(colour, k), width=0.5, color=colour)


def bell(x, m=0.0, s=1.0):
    """The height of the bell curve with the mean m and the standard deviation s; the area is 1."""
    return math.exp(-((x - m) / s) ** 2 / 2) / (s * math.sqrt(2 * math.pi))


def within(k):
    """The share of the bell within k standard deviations of the mean."""
    return math.erf(k / math.sqrt(2))


assert [round(100 * within(k), 1) for k in (1, 2, 3)] == [68.3, 95.4, 99.7]
# The numbers of ways in which ten coins show 0 to 10 heads.
WAYS = [math.comb(10, k) for k in range(11)]
assert sum(WAYS) == 1024 and sum(w * (k - 5) ** 2 for k, w in enumerate(WAYS)) == 2560
assert sum(WAYS[4:7]) == 672 and sum(WAYS[2:9]) == 1002


def groups(n):
    """The means of the results of the rod in groups of n, in the order of the table."""
    return [mean(RESULTS[i:i + n]) for i in range(0, len(RESULTS) - n + 1, n)]


FOURS = groups(4)
assert len(FOURS) == 25 and abs(deviation(FOURS) - 1.27) < 0.005 and abs(S / 2 - 1.52) < 0.005

# The 2000 euro coins of shkedy2006, in grams. The list has no licence, so only the results of our own sums stand here:
# the standard deviation of all coins, and the means of the eight packages of 250 in the order of the list.
COINS_M, COINS_S = 7.5212, 0.0344
PACKAGES = [7.5197, 7.5232, 7.5095, 7.5311, 7.5314, 7.5152, 7.5230, 7.5167]
assert abs(mean(PACKAGES) - COINS_M) < 0.00005 and abs(deviation(PACKAGES) - 0.0076) < 0.00005
