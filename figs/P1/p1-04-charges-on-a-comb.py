"""P1, Chapter 4, fig:nuc-charges-on-a-comb. The thirteen charges of one drop (millikan1917, Table VII) on combs with three
different distances between the teeth."""

from _p1_04 import DROP, METAL, NEG, POS, UNIT, misfit

from chb.figlib import FULL, figure

OFF = 0.18          # a dot counts as beside a tooth when it is farther than this part of the unit


@figure("p1-04-charges-on-a-comb", size=(FULL, 2.35), kind="graph",
        alt="Three combs, one under the other, with the same thirteen dots. The teeth of the first comb are 4.0 apart, and "
            "most dots fall between the teeth. The teeth of the second are 4.917 apart, and each of the thirteen dots is at "
            "a tooth, from the 4th to the 17th; only the 15th tooth has no dot. The teeth of the third are 6.0 apart, and "
            "again most dots miss them.")
def charges_on_a_comb(c):
    k = 0.115
    for row, u in enumerate((4.0, UNIT, 6.0)):
        y = -1.75 * row
        good = abs(u - UNIT) < 1e-9
        c.segment((0, y), (89.5 * k, y), color=METAL, width=1.0)
        n = 0
        while n * u <= 89.5:
            c.segment((n * u * k, y), (n * u * k, y + 0.42), color=METAL, width=0.7)
            if good and n:
                c.text((n * u * k, y), str(n), pos="below", gap=2, size="footnotesize")
            n += 1
        for q in DROP:
            miss = abs(q / u - round(q / u)) > OFF
            c.circle((q * k, y + 0.62), 0.085, color=None if not miss else POS, fill=NEG if not miss else "white", width=0.9)
        c.text((-0.15, y + 0.25), f"unit {u:g}", pos="left", gap=2)
    assert not any(abs(q / UNIT - round(q / UNIT)) > OFF for q in DROP) and misfit(4.0) > 0.25 and misfit(6.0) > 0.25
