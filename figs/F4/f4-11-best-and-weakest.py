"""F4, Chapter 11, fig:han-best-and-weakest. How many pairs the group and single persons told apart in the two studies."""

import csv

from _f4_11 import GOOD, note, page

from chb.figlib import WIDE, figure

with open("data/F4/odour-pairs/extract/people.csv", newline="", encoding="utf-8") as f:
    ROWS = [{k: v if k == "study" else int(v) for k, v in r.items()} for r in csv.DictReader(f)]
assert [(r["weakest_person"], r["group_told_apart"], r["best_person"], r["pairs"]) for r in ROWS] == [(1, 3, 6, 10), (3, 5, 8, 9)]


@figure("f4-11-best-and-weakest", size=(WIDE, 1.75), aspect="auto", kind="graph",
        alt="Two lines over a scale from 0 to 10 pairs. Study of 1999 with 10 pairs: the weakest person 1, the group 3, the best person 6. "
            "Study of 2004 with 9 pairs: the weakest person 3, the group 5, the best person 8.")
def best_and_weakest(c):
    page(c, WIDE, 1.75)

    def x(n):
        return 1.2 + 0.88 * n

    for r, y in zip(ROWS, (3.35, 1.85)):
        c.segment((x(0), y), (x(r["pairs"]), y), color="light", width=6.0)
        c.segment((x(r["weakest_person"]), y), (x(r["best_person"]), y), color="accent", width=2.0)
        for k, name in (("weakest_person", "weakest"), ("best_person", "best")):
            c.circle((x(r[k]), y), 0.13, n=36, fill="white", color="accent", width=1.4)
            note(c, (x(r[k]), y + 0.5), name)
        c.circle((x(r["group_told_apart"]), y), 0.16, n=36, fill=GOOD, color=GOOD)
        note(c, (x(r["group_told_apart"]), y + 0.5), "group", GOOD)
        c.text((0.55, y), {"laska1999": "1999", "laska2004": "2004"}[r["study"]])
    c.segment((x(0), 1.2), (x(10), 1.2), width=0.8)
    for n in range(11):
        c.segment((x(n), 1.2), (x(n), 1.1), width=0.8)
        c.text((x(n), 0.82), str(n))
    note(c, (x(5), 0.33), "pairs told apart")
