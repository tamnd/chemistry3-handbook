"""F4, Chapter 8, fig:chn-long-names. The number word of a long chain, taken apart, with a stone for each carbon."""

from _f4_chain import CHAIN, COUNT, STEM, page
from _f4_tags import tag

from chb.figlib import FULL, figure

THREE = ((16, "hexa", 6, "deca", 10), (18, "octa", 8, "deca", 10), (12, "do", 2, "deca", 10))
for n, a, x, b, y in THREE:
    assert x + y == n and (a + b)[:-1] == STEM[n]


@figure("f4-08-long-names", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Three names taken apart. Hexadecane is hexa, six, and deca, ten, with six and ten stones: 16 carbons. Octadecane is octa, "
            "eight, and deca, ten: 18 carbons. Dodecane is do, two, and deca, ten: 12 carbons. The last letter a drops before the ending ane.")
def long_names(c):
    page(c, FULL, 1.75)
    for k, (n, a, x, b, y) in enumerate(THREE):
        low = 3.35 - k * 1.35
        r = tag(c, 0.3, low, a, 1.35, COUNT)
        r = tag(c, r, low, b[:-1], 1.25, CHAIN)
        tag(c, r, low, "ane", 1.0)
        for i in range(x):
            c.circle((4.75 + 0.41 * i, low + 0.31), 0.15, n=24, fill=COUNT, color="white", width=0.5)
        for i in range(y):
            c.circle((8.68 + 0.41 * i, low + 0.31), 0.15, n=24, fill=CHAIN, color="white", width=0.5)
        c.text((4.75 + 0.205 * (x - 1), low - 0.22), rf"\strut {x}", color=COUNT)
        c.text((8.68 + 0.205 * 9, low - 0.22), rf"\strut {y}", color=CHAIN)
        c.text((8.27, low + 0.31), "+", color="mutedtext")
        c.text((13.02, low + 0.31), rf"\strut = {n}", color="ink")
