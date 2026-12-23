"""E1, Chapter 8, fig:lau-survey. Three answers from a survey of 502 adults on cleaning products."""

import csv

from _e1 import page, tint
from _e1_08 import STRUT

from chb.figlib import FULL, figure

with open("data/E1/cleaning-survey-2020/extract/answers.csv", encoding="utf-8") as _f:
    _rows = {r["id"]: int(r["percent"]) for r in csv.DictReader(_f)}
BARS = (("they say that they know how to clean safely", _rows["sure-strong"] + _rows["sure-some"], "#6B7280"), ("they have heard: bleach must not meet ammonia", _rows["ammonia"], "#0F6868"),
        ("they have heard: bleach must not meet vinegar", _rows["vinegar"], "#0F6868"))
assert [v for _, v, _ in BARS] == [82, 58, 35]


@figure("e1-08-survey", size=(FULL, 1.75), kind="graph",
        alt="Three bars on a scale to 100 percent. 82 percent say that they know how to clean safely. 58 percent know that bleach must not meet ammonia, and 35 percent know "
            "that it must not meet vinegar.")
def survey(c):
    page(c, FULL, 1.75)
    k = 0.118
    for i, (words, v, colour) in enumerate(BARS):
        y = 3.35 - 1.42 * i
        c.text((0.3, y + 0.58), STRUT + words, pos="right", gap=0)
        c.path([(0.3, y - 0.3), (0.3 + 100 * k, y - 0.3), (0.3 + 100 * k, y + 0.3), (0.3, y + 0.3)], closed=True, color="muted", width=0.5)
        c.path([(0.3, y - 0.3), (0.3 + v * k, y - 0.3), (0.3 + v * k, y + 0.3), (0.3, y + 0.3)], closed=True, color=colour, width=0.9, fill=tint(colour, 0.6))
        c.text((0.3 + v * k + 0.15, y), STRUT + f"{v}\\%", pos="right", gap=0)
