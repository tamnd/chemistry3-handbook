"""F4, Chapter 8, fig:chn-lab-nonanes. Eight ways to share out eight carbons among four branches, and the alkanes of each way."""

from math import comb

from _f4_chain import COUNT, MARK, PLUS, page, tint

from chb.figlib import FULL, figure

KINDS = {0: 1, 1: 1, 2: 1, 3: 2, 4: 4}                                       # branches with so many carbons, fig:chn-branch-counts
WAYS = [(a, b, d, 8 - a - b - d) for a in range(4, -1, -1) for b in range(a, -1, -1) for d in range(b, -1, -1) if 0 <= 8 - a - b - d <= d]


def alkanes(way):
    out, how = 1, []
    for size in sorted(set(way), reverse=True):
        k, kinds = way.count(size), KINDS[size]
        ways = comb(kinds + k - 1, k)
        out *= ways
        if kinds > 1:
            how.append(f"{ways} pairs" if k == 2 else str(ways))
    return out, how


@figure("f4-08-lab-nonanes", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Eight rows. Each has a dark block for the middle carbon and rows of blocks for its four branches, which hold eight carbons "
            "together. The numbers of alkanes are 10, 8, 4, 4, 3, 3, 2 and 1, and their sum is 35.")
def lab_nonanes(c):
    page(c, FULL, 2.95)
    s, total = 0.36, 0
    c.text((0.45, 7.1), "middle", pos="right", gap=0, size="footnotesize")
    c.text((2.2, 7.1), "four branches with 8 carbons", pos="right", gap=0, size="footnotesize")
    c.text((9.2, 7.1), "kinds", size="footnotesize")
    c.text((11.9, 7.1), "alkanes", size="footnotesize")
    assert len(WAYS) == 8
    for i, way in enumerate(WAYS):
        y = 6.25 - 0.72 * i
        c.polygon([(0.75, y), (0.75 + s, y), (0.75 + s, y + s), (0.75, y + s)], fill=tint(COUNT, 0.4), color="ink", width=0.7)
        x = 2.2
        for size in way:
            if size == 0:
                continue
            for k in range(size):
                c.polygon([(x + k * s, y), (x + (k + 1) * s, y), (x + (k + 1) * s, y + s), (x + k * s, y + s)], fill=tint(MARK, 0.55), color="ink",
                          width=0.7)
            x += size * s + 0.32
        n, how = alkanes(way)
        total += n
        c.text((9.2, y + s / 2), r" $\times$ ".join(how) if how else "1", size="footnotesize")
        c.text((11.9, y + s / 2), rf"\textbf{{{n}}}", color=PLUS)
    assert total == 35
    c.segment((11.4, 1.07), (12.4, 1.07), color="ink", width=0.8)
    c.text((11.9, 0.7), rf"\textbf{{{total}}}", color=PLUS)
