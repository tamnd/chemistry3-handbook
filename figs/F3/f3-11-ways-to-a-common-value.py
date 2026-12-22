"""F3, Chapter 11, fig:man-ways-to-a-common-value. Mean, median, and mean with votes for the iodine."""

import math

from _f3_11 import BOTH, IN, IODINE, KNOWN, NINE, NIST, NIST_U95, OUT, join, mean, median, near, stdev, tint

from chb.figlib import FULL, figure


@figure("f3-11-ways-to-a-common-value", size=(FULL, 1.95), kind="graph",
        alt="An axis from 100 to 210 with the eleven means as small dots at the bottom. Above them three marks: the median at 131 in the middle of "
            "the certified band, the mean at 135, and the mean with votes at 140, outside of the band.")
def ways(c):
    def x(v):
        return 2.1 + 4.4 * (v - 100) / 110
    means = [mean(v) for v in IODINE.values()]
    voted = join([(k, mean(v), stdev(v) / math.sqrt(3)) for k, v in NINE.items()])
    assert near(voted[0], 140.4, 1) and near(voted[1], 0.4, 1) and near(math.sqrt(voted[2] / 8), 18, 0) and near(mean(means), 135, 0)
    assert round(100 * voted[3][list(NINE).index("L118")]) == 53 and near(median(means), 131.3, 1)
    c.polygon([(x(NIST - NIST_U95), 0), (x(NIST + NIST_U95), 0), (x(NIST + NIST_U95), 1.75), (x(NIST - NIST_U95), 1.75)], fill=tint(KNOWN, 0.8),
              color=tint(KNOWN, 0.8), width=0.2)
    c.segment((x(NIST), 0), (x(NIST), 1.75), color=KNOWN, width=0.9)
    c.text((x(NIST), 1.75), "certified", pos="above", color=KNOWN)
    c.segment((x(100), 0), (x(210), 0), width=0.6)
    for t in range(100, 211, 20):
        c.tick((x(t), 0))
        c.label((x(t), 0), str(t), pos="below", size="footnotesize", tick=True, gap=3)
    c.text((x(155), -0.42), "iodine, mg in 1 kg", pos="center")
    for m in means:
        c.point((x(m), 0.18), color=IN, r=2.1)
    c.text((x(100), 0.18), "the eleven means", pos="left", gap=8, size="footnotesize")
    for y, v, words, color in ((0.6, voted[0], "mean with votes", OUT), (1.0, mean(means), "plain mean", BOTH), (1.4, median(means), "median", BOTH)):
        c.segment((x(100), y), (x(210), y), color=tint("ink", 0.85), width=0.3)
        c.point((x(v), y), color=color, r=3.4)
        c.text((x(100), y), words, pos="left", gap=8)
        c.text((x(210), y), f"{v:.0f}", pos="right", gap=4, color=color)
