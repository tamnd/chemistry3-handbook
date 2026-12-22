"""F2, Chapter 2, fig:lbl-flame-over-circle. Two pictures that look alike, and one candle in two gases."""

from _f2_ghs import pictogram
from _f2_label import flame

from chb.figlib import FULL, figure

COLOURS = "real"


def candle(c, x, y, h):
    c.rounded_rect(x - 0.3, y, x + 0.3, y + 1.3, 0.05, fill="#F3ECD8", color="ink", width=0.8)
    c.segment((x, y + 1.3), (x, y + 1.5), width=1.0)
    flame(c, x, y + 1.42, h)


@figure("f2-02-flame-over-circle", size=(FULL, 1.95), panels=3, kind="drawing", ratios=(1.35, 0.8, 0.8),
        alt="A: the flame, it burns itself, and the flame over a circle, it makes other things burn. B: a candle in air with a flame of the "
            "usual size. C: the same candle in air with extra oxygen: the flame is much larger.")
def over_circle(a, b, d):
    a.view(-2.9, 2.9, -0.9, 3.3)
    b.view(-1.55, 1.55, -0.9, 3.3)
    d.view(-1.55, 1.55, -0.9, 3.3)
    for x, code, l1, l2 in ((-1.45, "GHS02", "burns", "itself"), (1.45, "GHS03", "makes other", "things burn")):
        pictogram(a, x, 1.6, 1.3, code)
        a.text((x, -0.15), l1, gap=0)
        a.text((x, -0.57), l2, gap=0)
    candle(b, 0, 0, 0.8)
    candle(d, 0, 0, 1.75)
    a.caption, b.caption, d.caption = "two pictures", "in air", "with extra oxygen"
