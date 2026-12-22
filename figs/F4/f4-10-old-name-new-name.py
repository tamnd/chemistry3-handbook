"""F4, Chapter 10, fig:rin-old-new. The length of thirty old names and of the systematic names for the same substances."""

import collections
import csv
import pathlib

from chb.figlib import WIDE, figure

from _f4_ring import COUNT, MARK, MINUS

with open(pathlib.Path(__file__).parents[2] / "data/F4/old-names/extract/names.csv", newline="", encoding="utf-8") as f:
    ROWS = list(csv.DictReader(f))


def length(name):
    """Letters and figures, without hyphens, commas, brackets and spaces."""
    return sum(ch.isalnum() for ch in name)


DOTS = {r["old_name"]: (length(r["old_name"]), length(r["systematic_name"])) for r in ROWS}
OLD, NEW = (sum(d[k] for d in DOTS.values()) for k in (0, 1))
assert (len(DOTS), OLD, NEW) == (30, 268, 580) and round(OLD / 30, 1) == 8.9 and round(NEW / 30, 1) == 19.3
assert [n for n, (a, b) in DOTS.items() if b < a] == ["formaldehyde"] and DOTS["formaldehyde"] == (12, 8)
assert max(DOTS, key=lambda n: DOTS[n][1] - DOTS[n][0]) in ("camphor", "citric acid") and DOTS["camphor"] == (7, 32)
NAMED = {"formaldehyde": "right", "camphor": "left", "citric acid": "right", "caffeine": "right", "vanillin": "right"}


@figure("f4-10-old-name-new-name", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="Thirty dots. To the right: the length of the old name, from 6 to 13. Up: the length of the systematic name, from 8 to 35. A dashed line shows "
            "equal length. Only one dot is below it, formaldehyde with 12 and 8. Camphor is far above it with 7 and 32, and citric acid with 10 and 35.")
def old_name_new_name(c):
    c.view(2.6, 18.4, -3.6, 40)
    c.axes(4, 17, 0, 37, xlabel=r"\text{old name}", ylabel=r"\text{systematic name}", xticks=(6, 8, 10, 12, 14), yticks=(10, 20, 30), origin=(4, 0), over=0.4)
    c.segment((4, 4), (16, 16), color="muted", width=0.9, dash="dashed")
    c.text((15.2, 17.6), "equal length", pos="top", gap=0, color="mutedtext")
    seen = collections.Counter()
    for name, (a, b) in DOTS.items():
        x = a + 0.17 * seen[(a, b)]                                  # two names with the same lengths stand side by side
        seen[(a, b)] += 1
        ink = MINUS if b < a else COUNT if name in NAMED else MARK
        c.point((x, b), color=ink)
        if name in NAMED:
            c.text((x, b), name, pos=NAMED[name], gap=5, color=ink)
