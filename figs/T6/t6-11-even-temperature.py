"""T6, Chapter 11, section 3. A published model: a bed at rest and a flying bed with the same catalyst."""

# names
from _t6 import FILL, page, plot, rect, says, tint, words
from _t6_09 import CLAY
from _t6_11 import FIRE

from chb.figlib import FULL, figure
# end

H = 2.9


@figure("t6-11-even-temperature", size=(FULL, H), kind="graph",
        alt="Two bars for a published model of one catalyst. The hottest place: almost 600 degrees Celsius in the bed at rest, about 300 in the flying bed, with the wall at 300. The hours until the conversion has fallen to 25 percent: 45 to 50 in the bed at rest, about 250 in the flying bed.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (3.0, 1.5, 6.6, 5.7), (0, 2), (0, 650), (), (0, 200, 400, 600), "", "hottest place in °C", grid=True)
    ah = plot(c, (9.0, 1.5, 12.6, 5.7), (0, 2), (0, 270), (), (0, 50, 100, 150, 200, 250), "", "hours to 25 percent", grid=True)
    for k, (v, h, colour, t) in enumerate(((600, 47.5, CLAY, "at rest"), (300, 250, FIRE, "flying"))):
        u = 0.55 + 0.95 * k
        x0, y0 = at(u - 0.3, 0)
        x1, y1 = at(u + 0.3, v)
        rect(c, x0, y0, x1, y1, colour=colour, fill=tint(colour, 0.6), layer=FILL)
        words(c, (x0 + x1) / 2, 1.18, t)
        x0, y0 = ah(u - 0.3, 0)
        x1, y1 = ah(u + 0.3, h)
        rect(c, x0, y0, x1, y1, colour=colour, fill=tint(colour, 0.6), layer=FILL)
        words(c, (x0 + x1) / 2, 1.18, t)
        words(c, (x0 + x1) / 2, y1 + 0.22, ("45 to 50", "about 250")[k])
    x, y = at(0.55, 600)
    words(c, x, y + 0.22, "almost 600")
    x, y = at(1.5, 300)
    words(c, x, y + 0.22, "even")
    says(c, 13.35, 0.4, "computed by Pappagallo and others, one catalyst at 300 °C")
