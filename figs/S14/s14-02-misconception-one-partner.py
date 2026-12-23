"""S14, Chapter 2, fig:giv-misconception-one-partner. The wrong idea and the measured picture of the hold in one flat layer."""

from _s14_02 import MARK, PUSH, STRUT, ion, page

from chb.figlib import FULL, figure

D = 1.12


@figure("s14-02-misconception-one-partner", size=(FULL, 2.1), kind="crystal",
        alt="Two flat layers with a sodium ion in the middle. Left, crossed out: one thick line to one chloride ion, called the bond, and three thin dashed lines to the others. "
            "Right: four equal lines to the four chloride ions of the layer.")
def misconception_one_partner(c):
    page(c, FULL, 2.1)
    for k, words in enumerate(("the wrong idea", "what X-rays find")):
        x, y = 3.3 + 6.9 * k, 3.0
        for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            q = (x + D * 1.35 * dx, y + D * 1.35 * dy)
            strong = k == 1 or dx == 1
            c.segment((x, y), q, color=MARK if k else (PUSH if strong else "muted"), width=2.2 if k else (4.5 if strong else 1.0), dash="solid" if strong else "dashed")
            ion(c, *q, False, 0.46)
        for dx in (-1, 1):
            for dy in (-1, 1):
                ion(c, x + D * 1.35 * dx, y + D * 1.35 * dy, True, 0.32, pale=True)
        ion(c, x, y, True, 0.34)
        c.text((x, 0.35), STRUT + words, color=PUSH if k == 0 else MARK)
    c.text((5.35, 3.85), STRUT + "“the bond”", pos="right", color=PUSH, size="footnotesize", gap=0)
    c.segment((0.35, 4.95), (0.95, 4.35), color=PUSH, width=2.4)
    c.segment((0.35, 4.35), (0.95, 4.95), color=PUSH, width=2.4)
    c.path([(7.35, 4.6), (7.55, 4.38), (7.95, 4.95)], color=MARK, width=2.4)
