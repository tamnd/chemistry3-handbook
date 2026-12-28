"""T3, Chapter 7, fig:cgr-thin-wet-far. A lorry full of straw and a lorry with plant oil, and the carbon in each load."""

from _t3 import MAIN, MARK, ROUND, page, ruler, says, square, tint, words
from _t3_07 import OLD, STALK, lorry, math

from chb.figlib import FULL, figure


@figure("t3-07-thin-wet-far", size=(FULL, 3.0), kind="drawing",
        alt="The lorry with straw is full to the roof, with 10.8 tonnes. The lorry with plant oil is less than a third full, with "
            "25 tonnes. Below, squares of one tonne of carbon: 4.1 for the straw and 19.3 for the oil.")
def views(c):
    page(c, FULL, 3.0)
    straw, oil = 90 * 0.120, 25
    cs, co = straw * 0.85 * 0.45, oil * 0.77
    assert (round(straw, 1), round(cs, 1), round(co, 2)) == (10.8, 4.1, 19.25)
    W, H = 4.4, 2.0
    for x, t, part, ink, name in ((0.5, cs, 1.0, STALK, f"straw: {straw:.1f} t"), (7.2, co, oil / 0.92 / 90, ROUND, "plant oil: 25 t")):
        mx, my = lorry(c, x, 4.4, W, H)
        c.polygon([(x, 4.4), (x + W, 4.4), (x + W, 4.4 + part * H), (x, 4.4 + part * H)], fill=tint(ink, 0.7), color=ink, width=0.8, layer=MAIN)
        if part == 1:
            for i in range(1, 6):
                c.segment((x + i * W / 6, 4.4), (x + i * W / 6, 4.4 + H), color=ink, width=0.7, layer=MARK)
            for i in (1, 2):
                c.segment((x, 4.4 + i * H / 3), (x + W, 4.4 + i * H / 3), color=ink, width=0.7, layer=MARK)
        words(c, x + W / 2, 6.9, name)
        n = math.ceil(t)
        for i in range(n):
            square(c, x + 0.42 * (i % 10), 2.6 - 0.42 * (i // 10), 0.42, OLD, part=1.0 if i < n - 1 else t - (n - 1))
    words(c, 0.5, 3.4, f"carbon: {cs:.1f} t", pos="right")
    words(c, 7.2, 3.4, "carbon: 19.3 t", pos="right")
    ruler(c, 0.5, 0.9, "1 t of carbon", a=0.42)
    says(c, 13.2, 0.45, "computed with our round numbers")
