"""A2, Chapter 6, fig:cnm-slipped. Record 554 of the BMRB, 1,3-dimethylbenzene: the measured curve above, and the lines of its own list below, which stand
2.68 ppm to the left."""

from _a2 import page
from _a2_06 import META, curve, even, rows, tags, trace, words

from chb.figlib import FULL, figure

H = 3.0
RAW = [float(q["shift_ppm"]) for q in rows("bmrb-carbons/extract/lines.csv") if q["record"] == "bmse000554"]
assert RAW[4:] == [24.039, 24.024]                      # the list has the line of the two CH3 twice
LIST = [round(v, 2) for v in (*RAW[:4], sum(RAW[4:]) / 2)]
assert sorted(LIST, reverse=True) == [140.47, 132.59, 130.84, 128.71, 24.03]
assert all(abs(a - b - 2.68) < 0.011 for a, b in zip(sorted(LIST, reverse=True), META, strict=True))


@figure("a2-06-problem-shifted-ruler", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Above, the measured curve with five lines at 137.79, 129.91, 128.16, 126.03 and 21.35 ppm and the three grey teeth of the solvent at 77. Below, five lines of one height from the list, "
            "at 140.47, 132.59, 130.84, 128.71 and 24.03, all a little to the left of those above.")
def slipped(c):
    page(c, FULL, H)
    x, y = curve("000554")
    tall = max(h for v, h in zip(x, y, strict=True) if any(abs(v - s) < 0.3 for s in META))
    s = trace(c, (0.4, 13.06, 3.9, 6.2), "000554", tall * 1.2, left=160, right=0, grey=((78, 76), (94.7, 93.7), (67.5, 66.5)), ticks=(), axis="", base=0.13, mark=False)
    words(c, 13.06, 7.0, "the curve", pos="left", gap=0)
    del s
    r = even(c, (0.4, 13.06, 1.15, 2.4), LIST, 0.75, ticks=(150, 100, 50, 0), left=160, mark=False)
    tags(r, LIST, 0.75, [f"{v:.2f}" for v in LIST], up=0.6, gap=1.12)
    words(c, 13.06, 3.4, "the list", pos="left", gap=0)
