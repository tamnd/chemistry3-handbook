"""F4, Chapter 12, fig:smi-errors. Each single wrong digit in the sixty CAS numbers of data/F4/f4-names, by place, and those that pass."""

import csv
from collections import Counter
from pathlib import Path

from _f4_12 import COUNT, MARK, page, tint

from chb.figlib import FULL, figure

NUMBERS = [r["cas"] for r in csv.DictReader(Path("data/F4/f4-names/extract/substances.csv").open())]


def good(ds):
    return sum(n * d for n, d in enumerate(ds[1:], 1)) % 10 == ds[0]


def slips():
    every, hidden = Counter(), Counter()
    for number in NUMBERS:
        ds = [int(x) for x in str(number).replace("-", "")][::-1]
        assert good(ds), number
        for i, old in enumerate(ds):
            for new in range(10):
                if new == old or (i == len(ds) - 1 and new == 0):      # a number does not begin with 0
                    continue
                every[i] += 1
                hidden[i] += good([*ds[:i], new, *ds[i + 1:]])
    return every, hidden


@figure("f4-12-which-errors-pass", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Eight bars, one for each place from the right. The check digit and the places 1, 3 and 7 have no slip that passes. At place 2 there are 60 of 540, at place 4 "
            "50 of 519, at place 5 153 of 338 and at place 6 25 of 219.")
def errors(c):
    page(c, FULL, 2.75)
    every, hidden = slips()
    assert (len(NUMBERS), sum(every.values()), sum(hidden.values())) == (60, 3324, 288)
    x0, y0, s = 1.5, 1.5, 4.3 / 540
    for v in (0, 200, 400):
        c.segment((x0, y0 + v * s), (13.0, y0 + v * s), color="light" if v else "ink", width=0.7 if v else 1.0)
        c.text((x0 - 0.45, y0 + v * s), str(v), size="footnotesize")
    c.label((0.3, 6.6), r"\strut wrong digits", pos="right", math=False, gap=0)
    for k in range(8):
        x = x0 + 10.7 - 1.42 * k
        c.path([(x - 0.42, y0), (x + 0.42, y0), (x + 0.42, y0 + every[k] * s), (x - 0.42, y0 + every[k] * s)], closed=True, fill=tint(MARK, 0.72), color=MARK, width=0.9)
        if hidden[k]:
            c.path([(x - 0.42, y0), (x + 0.42, y0), (x + 0.42, y0 + hidden[k] * s), (x - 0.42, y0 + hidden[k] * s)], closed=True, fill=COUNT, color=COUNT, width=0.9)
        c.text((x, y0 + every[k] * s + 0.27), f"{hidden[k]}" if hidden[k] else "0", color=COUNT)
        c.text((x, y0 - 0.32), rf"\strut {k}" if k else r"\strut check", size="footnotesize")
    c.text((x0 + 5.0, 0.55), r"\strut place, counted from the right")
    c.label((6.0, 6.6), r"\strut dark, with the number on top: passes the test", pos="right", math=False, gap=0, color=COUNT)
