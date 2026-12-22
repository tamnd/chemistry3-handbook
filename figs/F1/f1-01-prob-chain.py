"""F1, Chapter 1, fig:uni-prob-chain. The chain of a student for a pump, with one factor upside down."""

from _f1_01 import NUMBER, UNIT, WHOLE

from chb.figlib import FULL, figure

assert round(2.0 * 60 * 1000 * 0.15) == 18000 and round(2.0 * 60 / 1000 * 0.15, 3) == 0.018


@figure("f1-01-prob-chain", size=(FULL, 1.0), kind="drawing",
        alt="A chain of fractions: 2.0 millilitres per minute, times 60 minutes per 1 hour, times 1000 millilitres per 1 litre, times 0.15 "
            "mole per 1 litre, equals 18,000 and a question mark for the unit.")
def prob_chain(c):
    c.fixed = 1.0
    y = 0.75
    c.text((0, y), "2.0", pos="right", gap=0, color=NUMBER)
    for x, top, low, w in ((1.35, "mL", "min", 0.45), (3.4, "60 min", "1 h", 0.75), (6.1, "1000 mL", "1 L", 0.85), (8.9, "0.15 mol", "1 L", 0.85)):
        c.text((x, y + 0.4), top, pos="center", color=UNIT)
        c.segment((x - w, y), (x + w, y), color="ink", width=0.9)
        c.text((x, y - 0.42), low, pos="center", color=UNIT)
    for x in (2.2, 4.7, 7.5):
        c.text((x, y), r"$\times$", pos="center")
    c.text((10.25, y), "$=$", pos="center")
    c.text((10.65, y), "18,000", pos="right", gap=0, color=NUMBER)
    c.text((12.05, y), "?", pos="center", color=WHOLE)
