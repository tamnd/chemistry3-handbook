"""F2, Chapter 9, fig:tlc-strip-in-a-glass. The parts of a strip that is ready to run."""

from _f2_09 import GREEN, glass, note, page, strip

from chb.figlib import WIDE, figure


@figure("f2-09-strip-in-a-glass", size=(WIDE, 2.9), kind="apparatus",
        alt="A strip of filter paper hangs from a stick that lies across a glass. A clip holds it. Its end is in water, about one centimetre deep. A pencil line crosses the strip above the water, "
            "and a small green spot sits on the line. The strip touches neither the wall nor the floor of the glass.")
def strip_in_a_glass(c):
    page(c, WIDE, 2.9)
    x, k = 4.3, 0.065
    glass(c, x, 0.35, 3.2, 5.6, water=0.9)
    p = strip(c, (x - 10 * k, 0.75), k, h=92, start=20, front=-6, spots=[(10, 0, GREEN)], mark=False)
    y = 0.75 + 88 * k
    c.segment((x - 2.3, y), (x + 2.3, y), color="#9A6B3F", width=4.0)
    c.path([(x - 0.22, y - 0.35), (x + 0.22, y - 0.35), (x + 0.22, y + 0.3), (x - 0.22, y + 0.3)], closed=True, fill="#5F6B78", color="ink", width=0.7)
    note(c, (6.9, 6.5), (x + 0.22, y), "stick and clip")
    note(c, (6.9, 4.6), (x + 0.6, 4.2), "strip of coffee filter")
    note(c, (6.9, 2.95), p(12.5, 0.4), "small spot of colour")
    note(c, (6.9, 2.2), p(18, 0), "start line, in pencil")
    note(c, (6.9, 1.2), (x + 1.4, 1.1), "water, under the line")
