"""F7, Chapter 7, fig:apt-double. The table of D3h as four copies of the table of D3."""

from _f7_07 import ROWS, blocks, page, table

from chb.figlib import FULL, figure


@figure("f7-07-double-by-a-mirror", size=(FULL, 2.3), kind="drawing",
        alt="At the left the table of D3 with three rows and three columns. An arrow leads to the table of D3h with six rows and six columns. Its four blocks are copies of the first table. The blocks at the upper left, upper right and lower left are blue and equal. The one at the lower right is orange, and each number in it has the opposite sign.")
def double(c):
    page(c, FULL, 2.3)
    a = ROWS["D3h"]
    assert all(a[r + "'"][:3] == a[r + "'"][3:] == a[r + "''"][:3] == ROWS["D3"][r] and a[r + "''"][3:] == tuple(-v for v in ROWS["D3"][r]) for r in ROWS["D3"])
    w, h, first = 0.88, 0.68, 1.05
    blocks(c, 6.7, 5.35, 3, w, h, first)
    table(c, 0.15, 4.2, "D3", w=w, h=h, first=first, more=False)
    table(c, 6.7, 5.35, "D3h", w=w, h=h, first=first, more=False)
    c.arrow((4.2, 2.85), (6.4, 2.85), color="muted", width=1.6)
    c.text((5.3, 3.65), "one more", size="small")
    c.text((5.3, 3.2), "sign", size="small")
    c.label((5.3, 2.4), r"\sigma_\mathrm{h} = \pm 1", pos="center", size="small")
