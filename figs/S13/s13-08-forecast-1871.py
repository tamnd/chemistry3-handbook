"""S13, Chapter 8, fig:men-forecast-1871. The forecast of 1871 on a page, and an empty frame beside it."""

from _s13 import page

from chb.figlib import FULL, figure, tint

LINES = [("One atom:", "about 72 times as heavy as hydrogen"), ("One cubic centimetre:", "about 5.5 g"), ("With oxygen:", "4.7 g in one cubic centimetre"),
         ("With chlorine:", "a liquid that boils at about 90 °C")]


@figure("s13-08-forecast-1871", size=(FULL, 2.9), kind="drawing",
        alt="On the left a page with the year 1871 and the words: an element that nobody has found. One atom is about 72 times as "
            "heavy as hydrogen, one cubic centimetre weighs about 5.5 grams, the oxide 4.7 grams, and the chloride is a liquid that "
            "boils at about 90 degrees Celsius. On the right an empty picture frame with a question mark.")
def forecast(c):
    page(c, FULL, 2.9)
    c.path([(0.3, 0.4), (7.7, 0.4), (7.7, 7.0), (0.3, 7.0)], closed=True, color="muted", width=0.8, fill=tint("#CA8A04", 0.93))
    c.text((0.7, 6.45), "1871", pos="right", size="large")
    c.text((0.7, 5.75), r"\textbf{An element that nobody has found}", pos="right")
    for k, (a, b) in enumerate(LINES):
        y = 4.95 - 1.16 * k
        c.text((0.7, y), a, pos="right", color="mutedtext", size="footnotesize")
        c.text((0.7, y - 0.45), b, pos="right")
    for d, w in ((0.0, 2.0), (0.3, 0.8)):
        c.path([(8.6 + d, 1.5 + d), (12.9 - d, 1.5 + d), (12.9 - d, 6.4 - d), (8.6 + d, 6.4 - d)], closed=True, color="#7C2D12", width=w)
    c.label((10.75, 3.95), "?", pos="center", size="Huge", color="muted")
    c.text((10.75, 0.95), "no picture")
