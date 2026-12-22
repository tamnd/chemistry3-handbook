"""F2, Chapter 10, fig:mel-three-tubes. The solid of the first bottle, that of the second, and both ground together, at three temperatures.

The solids are urea and cinnamic acid, half and half by amount. That the mix is liquid at 125 °C comes from the simplest law, checked below.
"""

from _f2_10 import CINNAMIC, UREA, lowest, melted, tube

from chb.figlib import FULL, figure

AT = (70, 125, 136)
assert lowest(UREA, CINNAMIC)[1] > AT[0]
assert melted(CINNAMIC, UREA, 0.5, 125) == 1.0 and melted(UREA, CINNAMIC, 0.5, 125) == 1.0
assert AT[1] < 132 < 134 < AT[2]
SHOWS = (("dry", "dry", "dry"), ("dry", "dry", "clear"), ("clear", "clear", "clear"))


@figure("f2-10-three-tubes", size=(FULL, 2.5), panels=3, kind="drawing",
        alt="Three thin tubes side by side at three temperatures. The first holds the solid of the first bottle, the second that of the second bottle, the third both ground "
            "together. At 70 degrees Celsius all three hold a dry powder. At 125 degrees the first two are still dry and the third is a clear liquid. At 136 degrees all three "
            "are clear liquids.")
def three_tubes(*cs):
    for c, t, row in zip(cs, AT, SHOWS, strict=True):
        c.view(-3.6, 3.6, -1.6, 5.6)
        for x, what, name, seed in zip((-2.1, 0, 2.1), row, ("1", "2", "1 + 2"), (4, 9, 13), strict=True):
            tube(c, x, 0, what, seed=seed, long=5.0)
            c.text((x, -0.95), name, gap=0, size="small")
        c.caption = f"{t} °C"
