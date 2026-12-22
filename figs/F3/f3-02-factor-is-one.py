"""F3, Chapter 2, fig:usi-factor-is-one. A fraction with the same mass on top and below, as two equal bars."""

from _f3_02 import GOOD, KG_PER_LB, POINT, tint

from chb.figlib import WIDE, figure

assert f"{KG_PER_LB:.4f}" == "0.4536"


@figure("f3-02-factor-is-one", size=(WIDE, 1.25), kind="drawing",
        alt="A fraction made of two bars of the same length. On top 0.4536 kilograms, below 1 pound. Beside it stands: equals 1. A second "
            "fraction has the pound on top and the kilograms below, and it also equals 1.")
def factor_is_one(c):
    for x, order in ((0, (("0.4536 kg", GOOD), ("1 lb", POINT))), (7.2, (("1 lb", POINT), ("0.4536 kg", GOOD)))):
        for y, (words, colour) in zip((0.2, -1.1), order, strict=True):
            c.polygon([(x, y), (x + 4.0, y), (x + 4.0, y + 0.9), (x, y + 0.9)], color=colour, width=0.9, fill=tint(colour, 0.75))
            c.text((x + 2.0, y + 0.45), words, pos="center", color=colour)
        c.segment((x - 0.25, 0), (x + 4.25, 0), width=1.1)
        c.text((x + 5.0, 0), "= 1", pos="center")
