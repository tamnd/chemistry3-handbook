"""P7, Chapter 2, fig:sit-time-line-pile. From the leg to the pile, true to time."""

from _p7 import STRUT, page

from chb.figlib import FULL, figure

EVENTS = ((1786, 1, 0.0, ["1786: the leg", "jumps at", "the iron fence"]), (1791, -1, 0.0, ["1791: Galvani", "prints his story"]),
          (1794, 1, 0.0, ["1794: a leg jumps", "without any metal"]), (1796, -1, 0.0, ["1796: two metals", "and no frog"]),
          (1800, 1, 0.0, ["1800: the pile,", "and water split", "with it"]), (1808, -1, -0.5, ["1808: Davy has", "2000 pairs"]))


@figure("p7-02-time-line-pile", size=(FULL, 1.95), kind="map",
        alt="A line of time from 1785 to 1810 with six marks: 1786 the leg jumps at the iron fence, 1791 Galvani prints his story, "
            "1794 a leg jumps without any metal, 1796 two metals and no frog, 1800 the pile and water split with it, 1808 Davy "
            "has 2000 pairs.")
def line(c):
    page(c, FULL, 1.95)
    y = 2.35

    def x(year):
        return 0.6 + (year - 1785) * 12.2 / 25

    c.arrow((x(1785) - 0.3, y), (x(1810) + 0.3, y), width=1.2)
    for year in range(1785, 1811, 5):
        c.segment((x(year), y - 0.1), (x(year), y + 0.1), width=0.6)
    for year, side, shift, lines in EVENTS:
        c.segment((x(year), y), (x(year), y + 0.75 * side), color="accent", width=1.0)
        c.circle((x(year), y), 0.09, color="accent", width=0.8, fill="accent")
        for k, words in enumerate(lines):
            row = y + 1.0 + 0.44 * (len(lines) - 1 - k) if side > 0 else y - 1.0 - 0.44 * k
            c.text((max(x(year) + shift, 1.35), row), STRUT + words)
    for year in (1785, 1790, 1795, 1800, 1805, 1810):
        c.text((x(year), y + (0.12 if year in (1790, 1805, 1810) else -0.12)), str(year), pos="above" if year in (1790, 1805, 1810) else "below", size="footnotesize", gap=1)
