"""P10, Chapter 7, section 3. The same age with three doubts."""

from _p10_07 import COUNT, chances, hill, page, plot, ranges, says, words

from chb.figlib import FULL, figure

H = 3.1
HELD = {u: ranges(2250, u, -1500, 500) for u in (100, 25, 12)}
assert max(HELD[100], key=lambda r: r[2])[:2] == (-546, -40) and max(r[2] for r in HELD[100]) > 92, HELD[100]
assert len(HELD[25]) == 2 and len(HELD[12]) >= 2 and all(b < -340 or a > -330 for a, b, _ in HELD[12]), HELD[12]


@figure("p10-07-better-count-still-two", size=(FULL, H), kind="graph",
        alt="Three rows for the radiocarbon age 2,250. With a doubt of 100 years the chance is one long low hill, mainly from 546 to 40 BC. With 25 years there are two hills with a gap between them. With 12 years the two groups are a little narrower and still two.")
def draw(c):
    page(c, FULL, H)
    for k, u in enumerate((100, 25, 12)):
        y = 5.45 - 2.1 * k
        at = plot(c, (3.0, y, 13.0, y + 1.6), (-700, 0), (0, 1.05), (-600, -500, -400, -300, -200, -100) if k == 2 else (), (), "year" if k == 2 else "", "", tick=lambda v: f"{-v} BC", head=k == 2)
        p = chances(2250, u, -1500, 500)
        hill(c, at, p, -700, -1, max(p.values()), HELD[u])
        words(c, 1.45, y + 0.8, rf"2,250 $\pm$ {u}", colour=COUNT)
    says(c, 13.35, 0.2, "our counts, computed on IntCal20")
