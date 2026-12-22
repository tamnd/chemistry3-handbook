"""F3, Chapter 10, fig:odd-one-hides-another. Eight readings in a heap, one at 5.0, and a tenth that hides it."""

from _f3_10 import FAR, READ, farthest, limit, mean, near, piles, stdev, tint

from chb.figlib import FULL, figure

EIGHT = [3.0, 3.1, 3.2, 3.2, 3.3, 3.3, 3.4, 3.5]
TENTH = (3.6, 5.0)
assert near(farthest([*EIGHT, 5.0]), 2.58, 2) and near(limit(9), 2.22, 2) and near(limit(10), 2.29, 2)
assert near(farthest([*EIGHT, 5.0, 5.0]), 1.86, 2) and near(farthest([*EIGHT, 5.0, 3.6]), 2.70, 2)


@figure("f3-10-one-hides-another", size=(FULL, 2.5), kind="graph",
        alt="Two number lines from 1.5 to 5.5 with ten dots each: eight between 3.0 and 3.5, one at 5.0, and a tenth. Above, the tenth is 3.6, "
            "and the grey zone ends at 4.77, before the dot at 5.0. Below, the tenth is 5.0 too, and the zone ends at 5.32, "
            "beyond both.")
def one_hides_another(c):
    def x(v):
        return 3.05 * (v - 1.5)
    for k, last in enumerate(TENTH):
        y = 2.7 - 2.7 * k
        d = [*EIGHT, 5.0, last]
        m, half = mean(d), limit(10) * stdev(d)
        assert near(m + half, (4.77, 5.32)[k], 2)
        c.polygon([(x(m - half), y), (x(m + half), y), (x(m + half), y + 1.25), (x(m - half), y + 1.25)], fill=tint("ink", 0.88),
                  color=tint("ink", 0.88), width=0.2)
        c.segment((x(1.5), y), (x(5.5), y), width=0.6)
        for t in (2, 3, 4, 5):
            c.tick((x(t), y))
            c.label((x(t), y), str(t), pos="below", size="footnotesize", tick=True, gap=3)
        for v, h in piles(d):
            c.point((x(v), y + 0.17 + 0.25 * h), color=FAR if v == 5.0 else READ, r=3.2)
        if k == 0:
            c.circle((x(last), y + 0.17), 0.19, color=READ, width=0.8)
        c.segment((x(m), y), (x(m), y + 1.25), width=0.9, dash="dashed")
        c.text((x(m), y + 1.25), f"mean {m:.2f}", pos="above", gap=2)
        c.text((x(m + half), y + 1.25), f"limit {m + half:.2f}", pos="above", gap=2)
        c.text((x(1.6), y + 1.55), "the tenth is " + ("3.6" if k == 0 else "5.0 too"), pos="right", gap=0)
