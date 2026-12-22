"""F3, Chapter 10, fig:odd-five-groups. The heap of the flour, with the results that are equal to the last digit in a ring."""

from collections import Counter

from _f3_10 import FAR, HEAP, PRINTED, READ, piles

from chb.figlib import FULL, figure

GROUPS = {v: n for v, n in sorted(Counter(HEAP).items()) if n > 1}
assert GROUPS == {2.2: 2, 2.4: 2, 3.03: 2, 3.4: 3, 3.7: 4}
_one = [float(v) for v in PRINTED if len(v.split(".")[1]) == 1]          # the text: 18 results with one digit, and 16 places for them
assert len(_one) == 18 and min(_one) == 2.2 and max(_one) == 3.7 and round((3.7 - 2.2) / 0.1) + 1 == 16


@figure("f3-10-wrong-five-groups", size=(FULL, 1.9), kind="graph",
        alt="A number line from 2.0 to 4.0 micrograms per gram with 22 dots. Equal results stand on each other in a ring: two at 2.2, two at 2.4, "
            "two at 3.03, three at 3.4 and four at 3.7. The other nine results stand singly.")
def five_groups(c):
    def x(v):
        return 6.2 * (v - 2.0)
    for v, k in piles(HEAP):
        c.point((x(v), 0.28 + 0.32 * k), color=FAR if v in GROUPS else READ, r=2.7)
    for v, n in GROUPS.items():
        top = 0.28 + 0.32 * (n - 1) + 0.24
        c.rounded_rect(x(v) - 0.21, 0.06, x(v) + 0.21, top, 0.2, color=FAR, width=0.9)
        c.label((x(v), top), f"{v:g}", pos="above", color=FAR, gap=3)
    c.segment((x(2), 0), (x(4), 0), width=0.6)
    for t in (2.0, 2.5, 3.0, 3.5, 4.0):
        c.tick((x(t), 0))
        c.label((x(t), 0), f"{t:.1f}", pos="below", size="footnotesize", tick=True)
    c.text((x(3), -0.8), "copper in µg/g", pos="center", gap=0)
