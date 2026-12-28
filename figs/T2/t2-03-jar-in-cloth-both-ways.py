"""T2, Chapter 3, fig:cdc-jar-in-cloth-both-ways. A warm and a cold cup, bare and in two socks, after half an hour in a room of 20 °C."""

from _t2_03 import COLD, FULL, GREY, HEAT, cup, cup_later, degrees, figure, flux, goes, page, says, words


@figure("t2-03-jar-in-cloth-both-ways", size=(FULL, 3.0), kind="drawing",
        alt="Two pairs of cups in a room of 20 degrees. The warm cups start at 45 degrees; after 30 minutes the bare one has 37 and the one in socks 40 degrees. The cold cups "
            "start at 10 degrees; the bare one has 13 and the one in socks 12 degrees. The arrows go out of the warm cups and into the cold ones.")
def views(c):
    page(c, FULL, 3.0)
    for x, start, ink, title in ((0.9, 45, HEAT, "warm water, 45 °C at the start"), (7.7, 10, COLD, "cold water, 10 °C at the start")):
        words(c, x + 2.5, 7.2, title)
        for i, socks in enumerate((0, 2)):
            a = x + 0.45 + 2.95 * i
            cup(c, a, 2.0, 1.2, 3.2, ink, socks, paper=False)
            words(c, a + 0.6, 3.3, f"{cup_later(socks, start):.0f} °C")
            words(c, a + 0.6, 1.5, "bare" if not socks else "two socks")
            d = 0.16 * socks
            for side in (1, -1):
                for y in ((2.6, 4.2) if not socks else (3.4,)):
                    near, far = a + 0.6 + side * (0.68 + d), a + 0.6 + side * (1.3 + d)
                    p, q = ((near, y), (far, y)) if start > 20 else ((far, y), (near, y))
                    flux(c, p, q, "heat", width=1.4 if not socks else 1.0)
    words(c, 0.9, 6.1, "after 30 minutes in a room of 20 °C", pos="right", colour="mutedtext")
    c.segment((0.3, 1.95), (13.2, 1.95), color=GREY, width=1.6)
    words(c, 0.9, 0.6, "Heat goes out of the warm cups and into the cold ones. The socks slow both ways.", pos="right")
    says(c, 13.2, 0.1, "computed")
