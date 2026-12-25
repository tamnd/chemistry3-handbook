"""A3, Chapter 1, fig:ins-check-current. One lamp and one diode, without and with a grey glass. The second number is asked for."""

from _a3 import STRUT, page
from _a3_01 import diode, lamp, screen
from chb.figlib import WIDE, figure


@figure("a3-01-check-current", size=(WIDE, 1.9), kind="drawing",
        alt="Two rows. Above: a lamp shines on a diode, and the meter shows 42 nanoamperes. Below: the same with a grey glass between them that lets one half "
            "through, and the meter shows a question mark. A note says: 2 nanoamperes in the dark.")
def current(c):
    page(c, WIDE, 1.9)
    for y, words in ((3.75, "42 nA"), (1.65, "? nA")):
        c.polygon([(1.0, y - 0.22), (6.1, y - 0.22), (6.1, y + 0.22), (1.0, y + 0.22)], fill="#FFF3BF", color="#FFF3BF", width=0.2)
        lamp(c, 0.8, y, 0.32)
        if y < 3:
            c.polygon([(3.4, y - 0.22), (6.1, y - 0.22), (6.1, y + 0.22), (3.4, y + 0.22)], fill="#FFFBEB", color="#FFFBEB", width=0.2)
            c.polygon([(3.3, y - 0.65), (3.5, y - 0.65), (3.5, y + 0.65), (3.3, y + 0.65)], fill="#9CA3AF", color="#4B5563", width=1.0)
            c.text((3.4, y - 0.95), STRUT + "grey glass, lets one half through", color="mutedtext")
        diode(c, 6.1, y, h=0.9)
        c.segment((6.7, y + 0.2), (7.9, y + 0.2), color="#0F6868", width=1.0)
        c.segment((6.7, y - 0.2), (7.9, y - 0.2), color="#0F6868", width=1.0)
        screen(c, 8.95, y, words, w=2.1)
    c.text((8.95, 0.7), STRUT + "2 nA in the dark", color="mutedtext")
