"""Q1, Chapter 1, fig:col-guess-of-the-room. The sum for four choices of the longest wave, on a logarithmic axis for r."""

import math

from _q1 import GREY, MINUS, PLUS, SQUARE, TOTAL, page, tint
from _q1_01 import A0, RY, total

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CHOICES = ((0.25, "smallest spread", MINUS), (1.0, "once round", TOTAL), (math.pi ** 2 / 4, "half a wave, side to side", PLUS), (math.pi ** 2, "half a wave, nucleus to edge", SQUARE))
assert [round(k * A0, 1) for k, _, _ in CHOICES] == [13.2, 52.9, 130.6, 522.3] and [round(RY / k, 1) for k, _, _ in CHOICES] == [54.4, 13.6, 5.5, 1.4]


@figure("q1-01-guess-of-the-room", size=(FULL, 3.0), kind="graph", aspect="auto",
        alt="Four curves of the sum against r on a logarithmic axis from 5 to 2000 picometres. Each has one lowest place, at 13, 53, "
            "131 and 522 picometres, with minus 54, minus 14, minus 5.5 and minus 1.4 electronvolts.")
def guess(c):
    page(c, FULL, 3.0)
    box = (1.3, 1.25, 12.9, 6.5)
    f = ph.Frame(c, (math.log10(5), math.log10(2000)), (-60, 20), box=box)
    f.axes("", "", xticks=(), yticks=(-60, -40, -20, 0, 20), grid=True)
    for t in (5, 10, 20, 50, 100, 200, 500, 1000, 2000):
        x = math.log10(t)
        c.segment(f(x, -60), f(x, 20), color=tint(GREY, 0.7), width=0.4)
        c.text(f(x, -60), f"{t}", pos="below", gap=4, size="footnotesize")
    c.segment(f(f.xr[0], 0), f(f.xr[1], 0), color="muted", width=0.7)
    c.text(((box[0] + box[2]) / 2, 0.8), "$r$ in pm", pos="below", gap=3)
    c.text((box[0], 6.75), "sum in eV", pos="above right", gap=3)
    for k, _, colour in CHOICES:
        lo = next(r / 100 for r in range(300, 30000) if total(r / 100, c=k) < 20)
        f.curve(lambda x, k=k: total(10 ** x, c=k), math.log10(lo), f.xr[1], color=colour, width=1.8, dash="solid" if k == 1 else "dashed")
        c.points([f(math.log10(k * A0), -RY / k)], color=colour, r=2.8)
    for word, colour, at in (("smallest spread", MINUS, (1.25, -56)), ("once round", TOTAL, (0.96, 10)), ("side to side", PLUS, (1.715, 10)), ("nucleus to edge", SQUARE, (2.25, 10))):
        c.text(f(*at), word, pos="right", gap=0, size="footnotesize", color=colour)
