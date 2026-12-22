"""F3, Chapter 13, fig:con-two-disagree. How often two published results of one quantity are more than two uncertainties apart."""

from _f3_13 import FIXED, READ, tint

from chb.figlib import FULL, figure

# Bailey 2017, Table I, the column for z > 2, in percent; the first line is the bell curve
DATA = [("if all bars were honest", 5), ("particles", 16), ("atomic nuclei", 16), ("medicine", 18), ("constants of nature", 22), ("one sample, many laboratories", 35)]


@figure("f3-13-two-disagree", size=(FULL, 1.95), kind="graph",
        alt="Six bars. If all uncertainties were honest, 5 of 100 pairs of results would be more than two uncertainties apart. Found: 16 for "
            "particles, 16 for atomic nuclei, 18 in medicine, 22 for constants of nature and 35 where many laboratories measured one sample.")
def two_disagree(c):
    x0, u = 5.6, 0.19
    for i, (name, share) in enumerate(DATA):
        y, colour = 4.45 - 0.68 * i, FIXED if i == 0 else READ
        c.text((0, y), name, pos="right", gap=0)
        c.polygon([(x0, y - 0.21), (x0 + u * share, y - 0.21), (x0 + u * share, y + 0.21), (x0, y + 0.21)], fill=tint(colour, 0.35), color=colour, width=0.8)
        c.text((x0 + u * share + 0.15, y), str(share), pos="right", gap=0)
    c.segment((x0, 0.75), (x0, 4.75), width=0.8)
    c.text((0, 0.3), "Pairs out of 100 that are more than two uncertainties apart.", pos="right", gap=0)
