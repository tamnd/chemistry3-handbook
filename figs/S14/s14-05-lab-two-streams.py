"""S14, Chapter 5, fig:une-lab-two-streams. The setup of the home lab from the front, to scale: 1 cm on the table is 2 mm here."""

from _s14_05 import balloon, page, stream, tub, words
from chb.figlib import FILL, FULL, figure, tint

K = 0.2                                            # centimetres of the page for 1 cm on the table
WOOD = "#B08968"


@figure("s14-05-lab-two-streams", size=(FULL, 2.75), kind="apparatus",
        alt="Two boxes of the same height carry a strip of cardboard. A paper cup hangs in a hole of the strip, nearer to the left box. A stream falls from the "
            "cup into a plastic tub, which stands in a tray. Behind the stream stands paper with a ruler, ten centimetres below the cup. A balloon of 15 centimetres comes "
            "from the right at the height of the ruler. Marks on the tray show 3, 6 and 10 centimetres.")
def setup(c):
    page(c, FULL, 2.75)
    x, table = 4.75, 1.0
    floor, top = table + 0.12, table + 26 * K
    c.segment((0.3, table), (13.1, table), color="ink", width=1.4)
    for a, b in ((x - 20 * K, x - 12.5 * K), (x + 32 * K, x + 39.5 * K)):
        c.path([(a, table), (b, table), (b, top), (a, top)], closed=True, fill=tint(WOOD, 0.6), color="ink", width=1.0)
        words(c, ((a + b) / 2, table + 2.6), "box", size="footnotesize")
    # the tray between the boxes
    c.path([(x - 11.5 * K, floor + 0.25), (x - 11 * K, floor - 0.06), (x + 30.5 * K, floor - 0.06), (x + 31 * K, floor + 0.25)], color="ink", width=1.6)
    # the paper with the ruler, behind the stream
    hole = top - 6.5 * K
    line = hole - 10 * K
    a, b = x - 8 * K, x + 5 * K
    c.path([(a, floor), (b, floor), (b, line + 0.8), (a, line + 0.8)], closed=True, fill=tint("#6B7280", 0.88), color=None, layer=FILL)
    c.path([(a, line - 0.18), (b, line - 0.18), (b, line + 0.18), (a, line + 0.18)], closed=True, fill=tint("#E0B84C", 0.55), color="ink", width=0.7)
    for i in range(1, 13):
        u = a + i * K
        c.segment((u, line + 0.18), (u, line + (0.02 if i % 5 == 0 else 0.09)), color="ink", width=0.5)
    # the strip and the cup
    c.path([(x - 20 * K, top), (x + 40 * K, top), (x + 40 * K, top + 0.1), (x - 20 * K, top + 0.1)], closed=True, fill=tint(WOOD, 0.2), color="ink", width=0.8)
    c.polygon([(x - 0.5, hole), (x + 0.5, hole), (x + 0.64, top - 0.55), (x - 0.64, top - 0.55)], fill=tint("#7DB7DE", 0.35), color=None)
    c.path([(x - 0.05, hole), (x - 0.5, hole), (x - 0.78, top + 0.2), (x + 0.78, top + 0.2), (x + 0.5, hole), (x + 0.05, hole)], color="ink", width=1.4)
    c.segment((x - 0.86, top + 0.2), (x + 0.86, top + 0.2), color="ink", width=2.2)
    tub(c, x, floor, 2.2, 0.65)
    stream(c, x, hole, floor + 0.3, w=0.06)
    # the balloon at the 6 cm mark, and the marks on the tray
    balloon(c, x + 13.5 * K, line, 1.5, knot=0)
    words(c, (x + 13.5 * K, line), "balloon", size="footnotesize")
    for d in (3, 6, 10):
        u = x + d * K
        c.segment((u, table - 0.02), (u, table - 0.25), color="#BE123C", width=1.2)
        c.label((u, table - 0.27), str(d), pos="below", size="footnotesize", gap=1.5, color="#BE123C")
    words(c, (x + 2.35, table - 0.47), "cm from the stream", size="footnotesize", colour="#BE123C", pos="right")
    # from the hole down to the ruler
    c.arrow((x - 1.0, hole), (x - 1.0, line + 0.18), width=0.9, both=True)
    c.segment((x - 1.2, hole), (x - 0.5, hole), color="muted", width=0.5, dash="dashed")
    words(c, (x - 1.12, (hole + line) / 2 + 0.25), "10 cm", size="footnotesize", pos="left")
    words(c, (x + 1.1, hole + 0.55), "cup with a hole", size="footnotesize", pos="right")
    words(c, (x - 0.98, line - 0.45), "ruler", size="footnotesize")
    words(c, (x + 26.5 * K, floor + 0.3), "tray", size="footnotesize")
