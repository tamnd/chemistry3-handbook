"""T4, Chapter 9, fig:crk-ethane-goes-back. The account of ethane for one tonne of ethene, with the stream that goes round."""

from _t4_09 import FULL, GOOD, diamond, figure, page, says, stream, unit, words

H = 2.6
PASS, PART = 0.65, 0.80
FRESH = 30.07 / 28.054 / PART
FURNACE = FRESH / PASS
assert [round(v, 2) for v in (FRESH, FURNACE, FURNACE - FRESH, FRESH - 1)] == [1.34, 2.06, 0.72, 0.34] and diamond


@figure("t4-09-ethane-goes-back", size=(FULL, H), kind="drawing",
        alt="A flow sheet. 1.34 tonnes of fresh ethane meet 0.72 tonnes that come back, so 2.06 tonnes go into the furnace. The columns part them into 1 "
            "tonne of ethene, 0.34 tonnes of other products and the 0.72 tonnes of ethane that go round.")
def views(c):
    page(c, FULL, H)
    y = 3.7
    mix = unit(c, 3.4, y, "+", w=0.8, h=0.8)
    f = unit(c, 6.4, y, ["furnace", "and quench"], w=2.3, colour="#B91C1C", strong=True)
    t = unit(c, 9.9, y, ["cold", "columns"], w=1.8, colour="#2F6FB0", strong=True)
    stream(c, (0.5, y), mix, says_="1.34 t")
    words(c, 1.7, y - 0.45, "fresh ethane")
    stream(c, mix, f, says_="2.06 t")
    stream(c, f, t, says_="2.06 t")
    stream(c, t, (12.7, y), says_="1 t")
    words(c, 11.85, y - 0.45, "ethene", colour=GOOD)
    stream(c, t, (9.9, 6.0), "gone")
    words(c, 10.1, 5.6, ["0.34 t: hydrogen,", "methane and more"], pos="right", colour="#8F5B00")
    stream(c, t, mix, "round", by=[(9.9, 1.5), (3.4, 1.5)])
    words(c, 6.65, 1.95, "0.72 t of ethane go round", colour="#6D28D9")
    says(c, 13.2, 0.35, "computed for invented shares")
