"""S13, Chapter 6, fig:tea-shells-one-to-twenty. The shells of the first 20 elements in their places."""

from _s13 import page, tile
from _s13_06 import SHELLS

from chb.figlib import FULL, figure


@figure("s13-06-shells-one-to-twenty", size=(FULL, 3.0), kind="periodic-table",
        alt="The first 20 elements in four rows and eight columns, each with its proton number and the electrons in its shells. Row 1: H "
            "1 and He 2. Row 2: from Li 2, 1 to Ne 2, 8. Row 3: from Na 2, 8, 1 to Ar 2, 8, 8. Row 4: K 2, 8, 8, 1 and Ca 2, 8, 8, 2. In "
            "each column the last number is the same, but for helium.")
def table(c):
    page(c, FULL, 3.0)
    w, h = 1.6, 1.62
    for z, (s, n) in enumerate(SHELLS.items(), 1):
        row = len(n)
        col = 7 if s == "He" else n[-1] - 1
        tile(c, 0.32 + col * w, 7.3 - row * (h + 0.1), s, top=str(z), low=", ".join(map(str, n)), w=w - 0.1, h=h)
    c.text((8.6, 0.85), "the last number is the count of the outer shell", pos="center", color="mutedtext")
