"""P1, Chapter 6, fig:orb-lab-darts-setup. The pen above the sheet, from the side, and the mark that it leaves, enlarged."""

from chb.figlib import FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them
PEN, WOOD, NEWS = "#1D4ED8", "#C9A77C", "#C9CDD3"


@figure("p1-06-lab-darts-setup", size=(FULL, 2.7), kind="apparatus",
        alt="Left, a table from the side. Several sheets of newspaper lie on it, and on them the sheet with the rings. A felt pen hangs "
            "upright with its tip down over the centre of the sheet. An arrow shows 20 centimetres from the paper to the tip. Right, the "
            "mark of one drop, enlarged: a thick dot with a thin tail. The dot is marked with the words count this end, and the tail with "
            "the words the pen fell over.")
def setup(c):
    c.path([(0, -0.45), (8.4, -0.45), (8.4, 0), (0, 0)], closed=True, width=0.8, fill=tint(WOOD, 0.35))
    for k in range(4):
        c.path([(1.0, 0.06 * k), (7.4, 0.06 * k), (7.4, 0.06 * k + 0.06), (1.0, 0.06 * k + 0.06)], closed=True, width=0.4, fill=NEWS)
    c.path([(1.8, 0.24), (6.6, 0.24), (6.6, 0.31), (1.8, 0.31)], closed=True, width=0.6, fill="#FFFFFF")
    x, y = 4.2, 3.2                                                     # the tip: 2.9 above the paper stand for 20 cm
    c.path([(x - 0.07, y), (x + 0.07, y), (x + 0.1, y + 0.2), (x - 0.1, y + 0.2)], closed=True, width=0.7, fill=PEN)
    c.path([(x - 0.1, y + 0.2), (x + 0.1, y + 0.2), (x + 0.17, y + 0.45), (x - 0.17, y + 0.45)], closed=True, width=0.7, fill="#E5E7EB")
    c.path([(x - 0.17, y + 0.45), (x + 0.17, y + 0.45), (x + 0.17, y + 2.0), (x - 0.17, y + 2.0)], closed=True, width=0.8, fill=tint(PEN, 0.45))
    c.segment((x, y - 0.1), (x, 0.4), color="muted", width=0.7, dash="dashed")
    c.arrow((x + 1.0, 1.75), (x + 1.0, 3.2), width=0.9)
    c.arrow((x + 1.0, 1.75), (x + 1.0, 0.33), width=0.9)
    c.segment((x + 0.3, 3.2), (x + 1.2, 3.2), color="muted", width=0.6)
    c.text((x + 1.0, 1.75), "20 cm", pos="right", gap=4)
    c.text((x + 0.17, 4.6), "washable felt pen, tip down", pos="right", gap=6)
    c.text((1.75, 1.0), "sheet with rings", pos="center", gap=0)
    c.segment((2.2, 0.8), (2.6, 0.34), color="muted", width=0.6)
    c.text((4.2, -0.8), "several sheets of newspaper on the table", pos="center", gap=0)
    # the mark
    o = (11.4, 2.5)
    c.circle(o, 1.75, color="muted", width=0.8, fill="#FFFFFF")
    c.segment((o[0] - 0.7, o[1] - 0.35), (o[0] + 0.95, o[1] + 0.5), color=PEN, width=2.0)
    c.circle((o[0] - 0.7, o[1] - 0.35), 0.17, color=None, fill=PEN)
    c.text((o[0] - 0.4, o[1] - 0.8), "count this end", pos="center", gap=0)
    c.text((o[0], o[1] + 1.05), "the pen fell over", pos="center", gap=0)
    c.text((o[0], 0.35), "the mark of one drop", pos="center", gap=0)
