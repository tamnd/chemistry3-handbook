"""A2, Chapter 5, fig:ifr-forest-compared. One substance in the hands of two people, and another substance: the forest of three measured curves."""

from _a2_05 import FULL, GREY, WIDTH, Curve, page, record, text

from chb.figlib import figure

H = 3.55
ROWS = (("1", "amino-ester-468524"), ("2", "amino-ester-2-560010"), ("3", "diacid-316107"))


@figure("a2-05-forest-compared", size=(FULL, H), kind="spectrum",
        alt="Three measured curves from 1500 to 600. The first two have their deep valleys at the same places, 1293, 1014 and 752, and differ near 1100. The third one has another pattern.")
def forest(c):
    page(c, FULL, H)
    first = None
    for k, (name, data) in enumerate(ROWS):
        y = 6.45 - 2.62 * k
        s = Curve(c, (0.75, WIDTH - 0.3, y, y + 2.4), record(data), 1500, 600, range(1400, 599, -200) if k == 2 else (), "wavenumber in cm$^{-1}$" if k == 2 else "")
        text(c, 0.35, y + 1.7, name, size="normalsize")
        first = first or s
    for v in (1293, 1014, 752):
        c.segment((s.x(v), 3.85), (s.x(v), 8.85), color=GREY, width=0.5, dash="dotted")
