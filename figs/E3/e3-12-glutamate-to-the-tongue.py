"""E3, Chapter 12, fig:mbc-glutamate. Glutamic acid in a strong acid and in a weak one."""

from _e3_12 import (
    FULL,
    PROTEIN,
    draw,
    figure,
    page,
    panel,
    words,
)


@figure("e3-12-glutamate-to-the-tongue", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="Two skeletal formulas. Left, at pH 3, the side chain ends in COOH, and the charges plus one and minus one give zero. "
            "Right, at pH 6, the side chain ends in COO minus, and the total is minus one.")
def glutamate_to_the_tongue(c):
    page(c, FULL, 2.5)
    xy = {1: (-0.87, 0.5), 2: (0, 0), 3: (0, -1), 4: (0.87, 0.5), 5: (1.73, 0), 6: (2.6, 0.5), 7: (2.6, 1.5), 8: (3.46, 0), 9: (3.46, -1), 10: (4.33, 0.5)}
    for a, b, ph, end, total, x in ((0.15, 6.5, "pH 3", "[OH:1]", "in total: no charge", 1.35), (6.95, 13.31, "pH 6", "[O-:1]", "in total: one minus charge", 8.15)):
        panel(c, a, 1.0, b, 5.4)
        words(c, (a + b) / 2, 5.8, ph)
        draw(c, end + "[C:2](=[O:3])[CH2:4][CH2:5][CH:6]([NH3+:7])[C:8](=[O:9])[O-:10]", xy, x, 3.3, bond=0.82)
        c.circle((x + 0.42, 2.75), 1.05, color=PROTEIN, width=1.3, dash="dashed")
        words(c, (a + b) / 2, 0.5, total)
