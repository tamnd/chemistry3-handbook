"""S14, Chapter 7, fig:rng-solution-forms. All forms with three equal marks, and with two equal marks and one other."""

import itertools

from _s14 import page
from _s14_07 import ring, same

from chb.figlib import FULL, figure


def every(kinds):
    """All forms with these marks, each one once."""
    found = []
    for places in itertools.permutations(range(1, 7), len(kinds)):
        m = dict(zip(places, kinds, strict=True))
        if not any(same(m, o) for o in found):
            found.append(m)
    return found


THREE, MIXED = every(["dark"] * 3), every(["light", "dark", "dark"])
assert (len(THREE), len(MIXED), len(every(["light", "dark", "third"]))) == (3, 6, 10)


@figure("s14-07-solution-forms", size=(FULL, 2.35), kind="drawing",
        alt="Above, three rings of six with three dark marks: at 1, 2, 3; at 1, 2, 4; at 1, 3, 5. Below, six rings with a light mark at the top and two dark "
            "marks, at 2 and 3, 2 and 4, 2 and 5, 2 and 6, 3 and 4, 3 and 5.")
def solution(c):
    page(c, FULL, 2.35)
    for row, y in ((THREE, 4.6), (MIXED, 1.6)):
        for k, m in enumerate(row):
            x = 6.73 + 2.24 * (k - (len(row) - 1) / 2)
            ring(c, (x, y), 0.8, marks=m)
            c.text((x, y - 1.3), ", ".join(str(p) for p in sorted(m)), size="small")
