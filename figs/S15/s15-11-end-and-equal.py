"""S15, Chapter 11, fig:bur-end-and-equal. The equivalence point and the end point lie a part of a drop apart."""

from _s15 import MARK, page
from _s15_11 import CLEAR, FAINT, flask, words

from chb.figlib import FULL, figure, tint

COLOURS = "real"


@figure("s15-11-end-and-equal", size=(FULL, 2.5), kind="drawing",
        alt="A line for the volume that has left the tube. A band on it is one drop, 0.05 mL wide. Inside the band are two marks close together. Over the first stands equivalence point, the counts fit. Over the second stands end point, the eye sees pink. Before the band is a clear flask, after it a flask with pale pink.")
def f(c):
    page(c, FULL, 2.5)
    y = 1.55
    c.path([(4.4, y - 0.3), (9.4, y - 0.3), (9.4, y + 0.3), (4.4, y + 0.3)], closed=True, width=0.8, color="muted", fill=tint(MARK, 0.88))
    c.arrow((0.4, y), (13.1, y), width=1.1)
    words(c, 12.0, 1.0, "volume")
    flask(c, 1.8, 2.15, 1.0, 1.3, CLEAR)
    flask(c, 11.6, 2.15, 1.0, 1.3, FAINT)
    for x, high, lines, side in ((6.2, 3.0, ["equivalence point:", "the counts fit"], -0.15), (7.7, 4.6, ["end point:", "the eye sees pink"], 0.0)):
        c.circle((x, y), 0.1, n=24, color=MARK, width=1.0, fill=MARK)
        c.segment((x, y + 0.12), (x, high + 0.1), color=MARK, width=1.0)
        words(c, x + side, high + 0.85, lines, color=MARK)
    c.brace((9.4, y - 0.4), (4.4, y - 0.4))
    words(c, 6.9, 0.55, "one drop, 0.05 mL")
