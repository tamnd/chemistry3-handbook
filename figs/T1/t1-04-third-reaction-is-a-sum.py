"""T1, Chapter 4, Section 5. fig:rxb-third-reaction-is-a-sum. Two equations added give the third one."""

from _t1 import GREY, page, tint, words
from _t1_04 import GREEN, TEX, same

from chb.figlib import BACK, FULL, figure

H = 2.4
ONE = ({"CH4": 1, "H2O": 1}, {"CO": 1, "H2": 3})
TWO = ({"CO": 1, "H2O": 1}, {"CO2": 1, "H2": 1})
THREE = ({"CH4": 1, "H2O": 2}, {"CO2": 1, "H2": 4})
for _a, _b in (ONE, TWO, THREE):
    same(_a, _b)
for _s in {"CH4", "H2O", "CO", "CO2", "H2"}:
    _n = [b.get(_s, 0) - a.get(_s, 0) for a, b in (ONE, TWO, THREE)]
    assert _n[0] + _n[1] == _n[2]
X = {("in", "CH4"): 2.0, ("in", "CO"): 3.9, ("in", "H2O"): 5.7, ("out", "CO"): 8.0, ("out", "CO2"): 9.8, ("out", "H2"): 11.7}


@figure("t1-04-third-reaction-is-a-sum", size=(FULL, H), kind="drawing",
        alt="Two equations below each other, with each substance in its own column. First: methane and water give carbon monoxide and three hydrogen. Second: carbon monoxide and water give carbon dioxide and one hydrogen. The carbon monoxide is crossed out on both sides. Below a line stands the sum: methane and two water give carbon dioxide and four hydrogen.")
def way(c):
    page(c, FULL, H)
    for y, (a, b) in zip((4.9, 3.4, 1.4), (ONE, TWO, THREE)):
        for side, flows in (("in", a), ("out", b)):
            xs = sorted((X[side, s], s) for s in flows)
            for i, (x, s) in enumerate(xs):
                words(c, x, y, "$" + (rf"{flows[s]}\," if flows[s] > 1 else "") + TEX[s][1:])
                if i:
                    words(c, (xs[i - 1][0] + x) / 2, y, "$+$")
                if s == "CO":
                    c.segment((x - 0.5, y - 0.25), (x + 0.5, y + 0.25), color=GREY, width=1.4)
        c.arrow((6.45, y), (7.25, y), width=1.1)
    c.segment((1.2, 2.45), (12.5, 2.45), width=1.2)
    words(c, 0.75, 3.4, "$+$")
    c.rounded_rect(1.2, 0.8, 12.5, 2.0, 0.12, color=GREEN, width=0.9, fill=tint(GREEN, 0.88), layer=BACK)
