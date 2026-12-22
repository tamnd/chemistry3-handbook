"""F4, Chapter 8, fig:chn-hexane-search. The plan of the search: the chain gets shorter, and the carbons that are left become branches."""

from itertools import combinations_with_replacement

from _f4_chain import CHAIN, COUNT, MINUS, SIDE, page

from chb.figlib import FULL, figure


def sets(chain, left):
    """The places for so many methyl groups on a chain, each once: never at an end, at most two on a carbon, the lower set."""
    out = set()
    for s in combinations_with_replacement(range(2, chain), left):
        if max(map(s.count, s), default=0) <= 2:
            out.add(min(s, tuple(sorted(chain + 1 - k for k in s))))
    return sorted(out)


PLAN = {6: sets(6, 0), 5: sets(5, 1), 4: sets(4, 2)}
assert PLAN == {6: [()], 5: [(2,), (3,)], 4: [(2, 2), (2, 3)]} and sets(3, 3) == []


@figure("f4-08-hexane-search", size=(FULL, 2.35), aspect="auto", kind="map",
        alt="Four rows. A chain of six leaves no carbon and gives one alkane. A chain of five leaves one carbon, at place 2 or 3: two alkanes. "
            "A chain of four leaves two carbons, at 2,2 or 2,3: two alkanes. A chain of three leaves three carbons, and carbon 2 has room for "
            "two only: none. The sum is five.")
def hexane_search(c):
    page(c, FULL, 2.35)
    for x, words in ((1.9, "chain"), (5.4, "left over"), (8.7, "places"), (12.2, "alkanes")):
        c.text((x, 5.6), rf"\strut {words}", color="mutedtext")
    rows = ((6, "none needed", 1), (5, "2 or 3", 2), (4, "2,2 or 2,3", 2), (3, "no room for three", 0))
    for k, (n, places, many) in enumerate(rows):
        assert many == len(PLAN.get(n, []))
        y = 4.85 - 0.95 * k
        for i in range(n):
            c.circle((0.55 + 0.52 * i, y), 0.17, n=30, fill=CHAIN, color="white", width=0.6)
        for i in range(6 - n):
            c.circle((4.9 + 0.52 * i, y), 0.17, n=30, fill=SIDE, color="white", width=0.6)
        c.text((8.7, y), rf"\strut {places}", color="ink" if many else MINUS)
        c.text((12.2, y), rf"\strut \textbf{{{many}}}", color=COUNT if many else MINUS)
    c.segment((11.5, 1.45), (12.9, 1.45), width=0.9)
    c.text((12.2, 1.05), rf"\strut \textbf{{{sum(r[2] for r in rows)}}}", color=COUNT)
    c.text((8.7, 1.05), r"\strut together")
