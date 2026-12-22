"""F2, Chapter 10, fig:mel-lab-five-tubes. The five tubes of the supervised page, as they look at 133 °C, and the question that each of them answers."""

from _f2_04 import STEEL
from _f2_10 import MELT, STRANGER, tint, tube

from chb.figlib import FULL, figure

GOLD = "#8A6A2F"
TUBES = (("dry", ("real", "aspirin"), "how hot is right?", STEEL), ("dry", ("the solid", "of the student"), "is it pure?", MELT),
         ("dry", ("1 and 2,", "half and half"), "is it aspirin?", STRANGER), ("clear", ("before the", "second crystals"), "has it helped?", GOLD),
         ("clear", ("1 with", "salicylic acid"), "can it say no?", STEEL))


@figure("f2-10-lab-five-tubes", size=(FULL, 2.9), kind="drawing",
        alt="Five thin tubes in a row at 133 degrees Celsius. Tubes 1, 2 and 3, with real aspirin, the solid of the student and a mix of both, are dry. Tube 4, the solid before the "
            "second crystallization, and tube 5, aspirin with salicylic acid, are clear liquids. Under each tube stands the question that it answers.")
def five(c):
    c.view(0, 25, 0, 11.6)
    for i, (what, name, asks, colour) in enumerate(TUBES):
        x = 2.5 + 5 * i
        c.rounded_rect(x - 2.4, 0.1, x + 2.4, 1.6, 0.2, fill=tint(colour, 0.86), color=colour, width=1.0)
        c.text((x, 0.85), r"\strut " + asks, gap=0, size="footnotesize")
        tube(c, x, 4.6, what, seed=60 + i, long=5.2)
        c.text((x, 10.7), rf"\textbf{{{i + 1}}}", gap=0)
        for k, line in enumerate(name):
            c.text((x, 3.6 - 0.9 * k), r"\strut " + line, gap=0, size="small")
