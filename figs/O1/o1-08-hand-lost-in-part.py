"""O1, Chapter 8, fig:sub-hand-lost. Shares of the molecules that were covered from behind, from the numbers of 1937."""

import numpy as np
from _o1_08 import HAND, TURNED, page, table, tint, words

from chb.figlib import FULL, figure

PHENYL = {r["run"]: r["purity"] for r in table("angles-1937", "phenylethyl")}
left = lambda run: abs(float(PHENYL[run].split()[0]))
OCTYL = next(abs(float(r["kept_percent_corrected"])) for r in table("angles-1937", "octyl")
             if r["run"] == "2" and r["product"] == "octan-2-ol")
# The authors divided by 53.8 degrees for a pure chloride. The report of 1953 gives 109 to 133 degrees, so each excess is larger. The bars take the middle.
OLD, LOW, HIGH = 53.8, 109, 133
share = lambda run, pure: (100 + left(run) * pure / OLD) / 2
SHARES = [100, (100 + OCTYL) / 2, *(share(r, (LOW + HIGH) / 2) for r in ("1a", "3", "5a")), 50]
assert [round(s) for s in SHARES] == [100, 83, 70, 56, 52, 50], SHARES
assert [(round(share(r, LOW)), round(share(r, HIGH))) for r in ("1a", "3", "5a")] == [(68, 72), (55, 57), (52, 52)]
ROWS = (("each act turns (SN2)", "", "100"), ("2-bromooctane", "ethanol with 40 \\% water", "83"),
        ("1-chloro-1-phenylethane", "water", "about 70"), ("", "propanone with 40 \\% water", "about 56"), ("", "propanone with 20 \\% water", "about 52"),
        ("half and half", "", "50"))


@figure("o1-08-hand-lost-in-part", size=(FULL, 2.5), kind="graph",
        alt="Six bars from 0 to 100 percent, each split into molecules covered from behind and from the front. From behind: 100 percent for SN2, 83 for 2-bromooctane, "
            "about 70, 56 and 52 for 1-chloro-1-phenylethane in water and in propanone with less and less water, and 50 for half and half.")
def hand_lost(c):
    page(c, FULL, 2.5)
    x0, x1 = 7.2, 12.4
    for i, ((name, where, say), s) in enumerate(zip(ROWS, SHARES, strict=True)):
        y = 5.0 - 0.8 * i
        m = x0 + (x1 - x0) * s / 100
        own = i in (0, 5)
        c.polygon([(x0, y - 0.25), (m, y - 0.25), (m, y + 0.25), (x0, y + 0.25)], fill=tint(TURNED, 0.75 if own else 0.35), color=None)
        if s < 100:
            c.polygon([(m, y - 0.25), (x1, y - 0.25), (x1, y + 0.25), (m, y + 0.25)], fill=tint(HAND, 0.88 if own else 0.72), color=None)
        words(c, 0.2, y, name, "mutedtext" if own else "ink", "right")
        words(c, x0 - 0.15, y, where, "mutedtext", "left")
        words(c, x0 + 0.15, y, say + r" \%", "ink", "right")
    c.path([((x0 + x1) / 2, 0.65), ((x0 + x1) / 2, 5.4)], color="ink", width=0.8, dash="dashed")
    words(c, x0, 5.85, "from behind, turned", TURNED, "right")
    words(c, x1 + 0.9, 5.85, "from the front", HAND, "left")
    words(c, (x0 + x1) / 2, 0.35, r"50 \%", "mutedtext")
