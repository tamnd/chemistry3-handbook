"""O1, Chapter 12, fig:rad-printed-exchange. The two shares of 2-methylpropane as four pages print them, as a lecture gives them, and as they come out."""

from _o1_12 import KIND, RATE, RIGHT, SHARES, WRONG, page, shares, tint, words

from chb.figlib import FULL, figure

H = 2.3
ROWS = [r for r in SHARES if r["alkane"] == "2-methylpropane" and r["halogen"] == "chlorine"]
TERTIARY = sorted(float(r["percent"]) for r in ROWS if r["place"] == "tertiary")
assert TERTIARY == [36, 65, 65, 65, 65]
COUNTED = shares((9, 1), (RATE["chlorine"]["primary"], RATE["chlorine"]["tertiary"]))[1]


@figure("o1-12-a-printed-exchange", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three bars of 100 percent for 2-methylpropane and chlorine. Four pages print 35 percent on an outer carbon and 65 percent on the "
            "middle carbon. A lecture gives 64 and 36. The count of nine hydrogens at rate 1 and one at rate 5 gives 64 and 36. The rate for the one "
            "tertiary hydrogen is then 16.7, 5.1 and 5.0.")
def a_printed_exchange(c):
    page(c, FULL, H)
    x0, k = 2.75, 0.079
    for i, (name, v, colour) in enumerate((("four pages", 65.0, WRONG), ("a lecture", 36.0, RIGHT), ("the count", COUNTED, RIGHT))):
        y, m = 4.0 - 1.05 * i, x0 + k * (100 - v)
        for a, b, kind, share in ((x0, m, "primary", 100 - v), (m, x0 + 100 * k, "tertiary", v)):
            c.polygon([(a, y - 0.34), (b, y - 0.34), (b, y + 0.34), (a, y + 0.34)], fill=tint(KIND[kind], 0.6), color="ink", width=0.7)
            words(c, (a + b) / 2, y, "%.0f" % share)
        words(c, x0 - 0.25, y, name, pos="left")
        factor = v / (100 - v) * 9
        words(c, 11.9, y, "%.1f" % factor, colour)
    words(c, x0, 4.95, "9 outer H", KIND["primary"], pos="right")
    words(c, x0 + 100 * k, 4.95, "1 middle H", KIND["tertiary"], pos="left")
    words(c, 11.9, 5.35, "rate for")
    words(c, 11.9, 4.92, "the middle H")
    words(c, x0 + 50 * k, 0.95, "share in percent")
