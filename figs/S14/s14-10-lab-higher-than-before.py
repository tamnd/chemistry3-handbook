"""S14, Chapter 10, fig:ice-lab-higher. The cup of the home lab in the evening, in the morning and after the ice has melted."""

from _s14 import MARK, page
from _s14_10 import ICE, ICE_FILL, WOOD, glass

from chb.figlib import FILL, FULL, figure, tint

LEVEL = 2.6                                        # cm on the page for 5 cm of water
UP = 0.09 * LEVEL                                  # the ice needs 9 percent more room
HIGH = 4.4
assert LEVEL < 2 / 3 * HIGH


@figure("s14-10-lab-higher-than-before", size=(FULL, 3.0), kind="apparatus",
        alt="An open cup of soft plastic, three times. In the evening the water stands at a line, less than two thirds of the way up. In the morning the ice stands above the line and "
            "has a hill in the middle. When it has melted, the water is at the line again.")
def cup(c):
    page(c, FULL, 3.0)
    y0 = 1.35
    c.polygon([(0.2, y0 - 0.3), (13.26, y0 - 0.3), (13.26, y0 - 0.05), (0.2, y0 - 0.05)], fill=tint(WOOD, 0.4), width=0.9)
    for k, (part, head, foot) in enumerate((("(a)", "evening", "water, 5 cm high"), ("(b)", "morning", "ice, higher than before"), ("(c)", "later", "melted, back at the line"))):
        x = 2.25 + 4.48 * k
        c.text((x - 1.95, 7.15), part, pos="right", gap=0)
        c.text((x, 7.15), head, size="small")
        ice = k == 1
        glass(c, x, y0, 1.25, HIGH, level=None if ice else LEVEL, foot=1.15)
        half = 1.15 + 0.1 * (LEVEL + UP) / HIGH
        if ice:
            top = [(x - half + 2 * half * j / 30, y0 + LEVEL + UP + 0.28 * (1 - (2 * j / 30 - 1) ** 2) ** 2) for j in range(31)]
            c.path([(x - 1.15, y0), *top, (x + 1.15, y0)], closed=True, fill=ICE_FILL, color=ICE, width=1.0, layer=FILL)
            c.text((x, y0 + 1.2), "ice", size="small")
        else:
            c.text((x, y0 + 1.2), "water", size="small")
        c.segment((x + half - 0.12, y0 + LEVEL), (x + half + 0.35, y0 + LEVEL), color=MARK, width=2.4)
        c.text((x + half + 0.42, y0 + LEVEL), "1", pos="right", gap=0, size="small", color=MARK)
        if ice:
            c.segment((x + half - 0.12, y0 + LEVEL + UP), (x + half + 0.35, y0 + LEVEL + UP), color="#BE123C", width=2.4)
            c.text((x + half + 0.42, y0 + LEVEL + UP + 0.12), "2", pos="right", gap=0, size="small", color="#BE123C")
        c.text((x, 6.2), "open", size="footnotesize", color="mutedtext")
        c.text((x, 0.55), foot, size="small")
