"""F1, Chapter 1, fig:uni-chapter-map. Four questions to a number with a unit, with the tool and what to watch."""

from _f1_01 import NUMBER, UNIT, WHOLE

from chb.figlib import FULL, figure, tint

WORDS = (("which value?", "head = number", "Whose is the", "power of ten?"),
         ("which unit?", "times one", "Does the old", "unit cancel?"),
         ("which formula?", "match the powers", "Is anything not", "on your list?"),
         ("which slope?", "rise over run", "What stands", "on the axes?"))


@figure("f1-01-chapter-map", size=(FULL, 2.45), panels=4, kind="drawing",
        alt="Four small pictures. A cell of a table: which value? Write head equals number. A fraction with a unit struck out: which unit? "
            "Multiply by one. Two stacks of blocks: which formula? Match the powers. A line with a triangle: which slope? Rise over run.")
def chapter_map(table, factor, blocks, graph):
    for c, (head, tool, first, second) in zip((table, factor, blocks, graph), WORDS, strict=True):
        c.fixed = 1.0
        c.view(-1.45, 1.45, -2.75, 2.35)
        c.text((0, 2.1), head, pos="center")
        c.text((0, -1.15), tool, pos="center", color=WHOLE)
        c.text((0, -1.8), first, pos="center")
        c.text((0, -2.35), second, pos="center")

    c = table
    c.polygon([(-1.1, -0.6), (1.1, -0.6), (1.1, 1.5), (-1.1, 1.5)], fill="#F6F4EE", color="muted", width=0.7)
    c.segment((-1.0, 0.15), (1.0, 0.15), color="ink", width=0.9)
    c.text((0, 1.18), "$10^5\\,k$", pos="center", color=WHOLE)
    c.segment((-0.55, 0.85), (0.55, 0.85), color="ink", width=0.8)
    c.text((0, 0.5), "1/s", pos="center", color=UNIT)
    c.text((0, -0.22), "3.38", pos="center", color=NUMBER)

    c = factor
    c.text((-0.95, 0.5), "J", pos="center", color=UNIT)
    c.text((-0.45, 0.5), r"$\times$", pos="center")
    c.text((0.5, 0.92), "1 L bar", pos="center", color=UNIT)
    c.segment((-0.15, 0.5), (1.15, 0.5), color="ink", width=0.9)
    c.text((0.5, 0.08), "100 J", pos="center", color=UNIT)
    for x, y in ((-0.95, 0.5), (0.77, 0.08)):
        c.segment((x - 0.2, y - 0.17), (x + 0.2, y + 0.17), color=NUMBER, width=1.5)

    c = blocks
    c.segment((-1.2, 0.45), (1.2, 0.45), color="ink", width=0.9)
    for x, y, word, colour in ((-0.62, 0.53, "m", NUMBER), (-0.62, 1.03, "m", NUMBER), (0.62, 0.53, "s", UNIT),
                               (0.62, -0.05, "m", NUMBER), (0.62, -0.55, "m", NUMBER)):
        c.polygon([(x - 0.4, y), (x + 0.4, y), (x + 0.4, y + 0.42), (x - 0.4, y + 0.42)], fill=tint(colour, 0.75), color=colour, width=0.8)
        c.text((x, y + 0.2), word, pos="center", color=colour)

    c = graph
    c.segment((-1.2, -0.55), (1.25, -0.55), color="ink", width=0.9)
    c.segment((-1.2, -0.55), (-1.2, 1.5), color="ink", width=0.9)
    c.segment((-1.05, -0.35), (1.1, 1.35), color=WHOLE, width=1.8)
    s = 1.7 / 2.15
    y0, y1 = -0.35 + s * 0.4, -0.35 + s * 1.7
    c.segment((-0.65, y0), (0.65, y0), color=UNIT, width=1.3)
    c.segment((0.65, y0), (0.65, y1), color=UNIT, width=1.3)
