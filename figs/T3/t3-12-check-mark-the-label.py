"""T3, Chapter 12, fig:gwr-check-mark-the-label. Six invented labels. The answers stand in the solutions."""

from _t3 import GONE, GREY, MASS, ROUND, WATER, page
from _t3_12 import pack

from chb.figlib import FULL, figure


@figure("t3-12-check-mark-the-label", size=(FULL, 3.0), kind="drawing",
        alt="Six packs. 1: Planet friendly. 2: Refill, 40 g of film in place of a 300 g bottle. 3: Sole 60 percent old tyres, upper "
            "new leather. 4: Nothing bad inside. 5: 30 percent greener. 6: Bring it back to any of our shops, we pay 2 back.")
def views(c):
    page(c, FULL, 3.0)
    for i, (kind, ink, lines) in enumerate((("box", MASS, ["Planet", "friendly"]), ("bag", WATER, ["Refill: 40 g of film", "in place of a bottle", "of 300 g"]), ("box", GONE, ["Sole: 60 percent old", "tyres. Upper: new", "leather"]),
                                            ("jar", ROUND, ["Nothing bad", "inside"]), ("bottle", GREY, ["30 percent", "greener"]), ("bottle", MASS, ["Bring it back to any", "of our shops. We pay", "2 back"]))):
        x, y = 2.3 + 4.43 * (i % 3), 4.25 - 3.65 * (i // 3)
        pack(c, x, y, 3.7, 2.2, lines, kind, ink, str(i + 1))
    for y in (4.21, 0.56):
        c.segment((0.2, y), (13.26, y), color=GREY, width=2.2)
