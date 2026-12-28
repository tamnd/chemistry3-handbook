"""T6, Chapter 13, section 7. What the old engineer saw."""

from _t6 import LINE, MADE, TUBE, page, plot, ring, says, words

from chb.figlib import FULL, figure

H = 3.3


@figure("t6-13-lab-invented-plant", size=(FULL, H), kind="graph",
        alt="Fourteen open rings each in two graphs over the days 0 to 364. Above, the conversion lies between 94.4 and 95.3 percent up to day 252 and then falls to 86.2. Below, the temperature climbs from 600 kelvin to 626 on day 196, jumps to 644 on day 224 and stays at 650 from day 280 on.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 4.95, 11.4, 7.3), (0, 370), (80, 100), (), (80, 90, 100), "", r"conversion, \%", grid=True)
    for k, x in enumerate((95.0, 94.4, 94.6, 95.3, 94.4, 95.1, 94.6, 94.8, 94.4, 94.6, 93.5, 91.5, 89.7, 86.2)):
        ring(c, *at(28 * k, x), TUBE)
    at = plot(c, (1.6, 1.35, 11.4, 3.7), (0, 370), (590, 660), (0, 56, 112, 168, 224, 280, 336), (600, 625, 650), "day", "temperature, K", grid=True)
    c.segment(at(0, 650), at(370, 650), color=LINE, width=1.4)
    for k, t in enumerate((600, 602, 607, 611, 618, 622, 626, 626, 644, 649, 650, 650, 650, 650)):
        ring(c, *at(28 * k, t), MADE)
    words(c, 11.75, at(0, 650)[1], "the limit", pos="right")
    says(c, 13.35, 0.2, "invented record")
